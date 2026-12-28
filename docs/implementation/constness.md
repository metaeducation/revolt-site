---
layout: default
title: Constness
parent: Implementation
nav_order: 6
permalink: /docs/implementation/constness/
---

# Constness

[Constness](/docs/concepts/constness/) describes the language feature: a
value that refers to a series can be a read-only view of it, and the
evaluator hands out read-only views of the literal source of function and
loop bodies.  That catches one of the oldest traps in Rebol, where a
function modifies a block or string in its own body by accident.

This page is about how it's built.  There are two halves:

* **The const bit.**  One bit in a Cell's header says the Cell is a
  read-only view.  The evaluator spreads that bit through code as it runs.

* **C `const`.**  Inside the interpreter, a series is reached through a
  `const` pointer unless a runtime check has said it can be modified.  The
  C++ build turns a missing check into a compile error.

The first half is the feature.  The second is what keeps it from having
holes.

## Where Read-Only Lives

The const bit is one of several ways a series can refuse a change.  They
differ in where the bit is kept, and so in what they cover:

| Bit | Kept on | Covers | Error |
|---|---|---|---|
| `CELL_FLAG_CONST` | the Cell | this one reference to the series | `const-value` |
| `FLEX_INFO_PROTECTED` | the series | every reference, until UNPROTECT | `series-protected` |
| `FLEX_INFO_FROZEN_SHALLOW` and `_DEEP` | the series | every reference, permanently | `series-frozen` |
| `FLEX_INFO_AUTO_LOCKED` | the series | frozen for you, e.g. as a MAP! key | `series-auto-frozen` |
| `FLEX_INFO_HOLD` | the series | every reference, while the series is running or being iterated | `series-held` |
| `FLEX_FLAG_FIXED_SIZE` | the series | growing it, while something holds pointers into it | `locked-series` |
| `CELL_FLAG_SLOT_AURA_PROTECTED` | a variable's Slot | assigning the variable | |

The const bit is the only one kept on the reference.  That's why it can be
lighter than a lock: two Cells can point at the same series, one const and
one not.

<!-- doctest: positive-test -->
```
b: copy [a b c]

e: sys.util/recover [append const b 'd]
assert [e.id = 'const-value]

append b 'd
assert [b = [a b c d]]
```

The series-level bits are tested together.  `Is_Flex_Read_Only()` masks
the four "info" bits in one operation, and only if one is set does
`Panic_If_Read_Only_Flex()` work out which error to report.

## The Wave of Constness

Code runs from a **feed**: the evaluator's cursor over the list it's
evaluating.  A feed has a `FEED_FLAG_CONST`, and it is deliberately the
same bit position as `CELL_FLAG_CONST`:

```c
#define CELL_FLAG_CONST  FLAG_LEFT_BIT(24)  // NOTE: Must be SAME BIT as FEED_FLAG_CONST
#define FEED_FLAG_CONST  FLAG_LEFT_BIT(24)
STATIC_ASSERT(FEED_FLAG_CONST == CELL_FLAG_CONST);
```

That lets the constness move between Cells and feeds with masks and ORs,
and no branches.  It happens at three points:

1. **A parameter marked `<const>` sets the bit on its argument.**  This
   is done during typechecking.  The loops take their bodies as
   `[<const> block! frame!]`, so REPEAT's view of its body is const no
   matter how the body was written.

2. **A feed takes the bit from the list it runs**, and also from the feed
   it was started from:

   ```c
   Flags flags = FEED_MASK_DEFAULT
       | (parent_flags & FEED_FLAG_CONST)  // inherit
       | (list->header.bits & CELL_FLAG_CONST);  // heed
   ```

3. **Every value the evaluator takes literally from a feed gets the
   feed's bit**, as it's copied out:

   ```c
   Copy_Cell_May_Bind(out, e, Feed_Binding(feed));
   out->header.bits |= (feed->flags.bits & FEED_FLAG_CONST);
   ```

So in `repeat 2 [append [] <item>]`, REPEAT's body is const (1), the feed
running it is const (2), and the `[]` handed to APPEND comes out of that
feed const (3).  APPEND's mutability check fails on the first time
through, before anything has been changed.

The wave only touches values taken literally from the source.  A value
fetched through a WORD! is copied from the variable with whatever bit it
had when it was stored, which is why this works:

```
block: []
repeat 2 [append block <item>]
```

FUNC keeps its body's const bit when it copies the body, so the body runs
const each time the function is called.  EVAL doesn't take its argument
as `<const>`, so it doesn't add constness, but it doesn't remove it
either: a const block passed to EVAL runs from a const feed.

**MUTABLE** clears the bit on a value.  `append mutable [] <item>` works
inside a loop because the `[]` comes out of the feed const, MUTABLE
returns a copy of the Cell without the bit, and that copy is a function
result, not something taken from the feed, so the wave never sees it.

### Running Code Is Held

A const view stops changes made through *that* reference, but a block
could also be changed through another reference while it's running.  So
when a feed starts on an array, it puts a HOLD on it (unless something
else already has, in which case it leaves the existing one alone):

<!-- doctest: negative-test match="series-held" -->
```
b: [append b <x>]
eval b
```

The hold is released when the feed is freed.  REMOVE-EACH holds its
series the same way while it decides what to remove.  FOR-EACH uses the gentler `FIXED_SIZE` flag
instead: the body may change items in place, but anything that would make
the series reallocate (and so move the items out from under the
enumeration) fails.

## Making `const` Do the Checking

R3-Alpha had PROTECT, and it leaked.  Every native that modified a series
had to remember to test the protection bit first, and many didn't, so
whether a protected series could be changed depended on which native you
called.  Nothing pointed out the missing tests.

Revolt's approach is to make the unchecked path the one that doesn't
compile.  The accessors that get a series out of a Cell return `const`
pointers:

```c
INLINE const Source* Cell_Array(const Cell* c) { ... }
```

All the routines that modify an array, string or binary take non-`const`
pointers.  So code holding only what `Cell_Array()` returns can read, but
can't call anything that writes.  The way to get a writable pointer is an
accessor with `Ensure_Mutable` in its name, which does the runtime check
and only then casts the `const` away:

```c
#define Cell_Array_Ensure_Mutable(v) \
    m_cast(Source*, Cell_Array(Ensure_Mutable(v)))

INLINE const Value* Ensure_Mutable(const Value* v) {  // (abbreviated)
    const Flex* f = cast(Flex*, CELL_PAYLOAD_1(v));
    Panic_If_Read_Only_Flex(f);       // PROTECT, FREEZE, HOLD...

    if (Not_Cell_Flag(v, CONST))
        return v;

    panic (Error_Const_Value_Raw(v));  // the const bit
}
```

There's one of these for each kind of series (`Cell_Binary_Ensure_Mutable`,
`Cell_Strand_Ensure_Mutable`, `List_At_Ensure_Mutable` and so on).  Where
the code already knows the value is mutable (it just made it, say),
`Known_Mutable` versions assert instead of checking.

The `m_cast()` in those accessors is one of the few places a `const` is
removed, and it's a [Needful](https://needful.metaeducation.com/cast)
cast, so it's easy to search for.  A native that forgets the check
doesn't have a bug waiting to be found by a test.  It fails to compile,
because it's trying to pass a `const` pointer to a routine that modifies.

## One Name for Both

This only works if constness flows *through* the helpers.  A function
like `Flex_Data()`, which returns a pointer to a series' contents, must
give back a `const` pointer for a `const` series and a mutable one
otherwise.  Otherwise reading data through any helper would lose the
mutability you'd checked for, or worse, give it back without a check.

C++ does this with two overloads of the same name.  C has no overloading,
so it would need two names for every helper (`Flex_Data()` and
`Mutable_Flex_Data()`, `Array_Head()` and `Mutable_Array_Head()`...), and
then two names for every macro built on them.  That multiplies quickly.

Revolt's sources are written so they build as C or C++, and the helpers
use three macros from `%c-extras.h`:

```c
MUTABLE_IF_C(void*, INLINE) Flex_Data(CONST_IF_C(Flex*) flex)
{
    CONSTABLE(Flex*) f = m_cast(Flex*, flex);
    ...
    return Flex_Data_Unchecked(f);
}
```

**In C** they expand to almost nothing:

```c
#define CONST_IF_C(param_type)            const param_type
#define MUTABLE_IF_C(return_type, ...)    __VA_ARGS__ return_type
#define CONSTABLE(param_type)             param_type
```

So the parameter is always `const` and the result is always mutable.  The
C build accepts anything and checks nothing.

**In C++** the function becomes a template, and the result type copies
the constness of whatever was passed in:

```c
#define MUTABLE_IF_C(ReturnType, ...) \
    template<typename T> \
    __VA_ARGS__ needful_mirror_const_t(T, ReturnType)

#define CONST_IF_C(ParamType)  T&&  // universal reference to arg

#define CONSTABLE(ParamType)  needful_mirror_const_t(T, ParamType)
```

`needful_mirror_const_t(From, To)` is `To` made `const` if `From` is
`const`, and made non-`const` if it isn't.  So `Flex_Data()` of a
`const Flex*` returns `const void*`, and of a `Flex*` returns `void*`, from one
definition with one name.  The `CONSTABLE` local is a copy of the
parameter with the matching constness, for the body to work with.

For a wrapper that only converts the result, `c_cast()` (a
"const-preserving cast") does the same job without a function:

```c
#define Get_Member_As_Foo(ptr)  c_cast(Foo*, Get_Member(ptr))
```

The cost is that the C build checks nothing: it will quietly hand back a
mutable pointer from a `const` input.  That's acceptable because nobody
relies on the C build for the checking.  The continuous integration
builds compile as C++, and that's where a missing `Ensure_Mutable` shows
up.  The release can then be built as C, with no difference in the code
generated.

## Why Not Lock All Source?

Making loaded source permanently read-only would catch the same bugs, more
simply.  But it would also rule out code that changes its own body on
purpose.  With the const bit catching the accidents, that becomes
something you have to ask for, and so a technique rather than a trap.
The best example is a "static" variable whose storage lives in the
function body: the STATIC function rewrites the block it's given into a
storage slot the first time it runs, and makes the variable an
[alias](/docs/implementation/lifting-ladder/#bedrock) for it.  That only
works because the body isn't locked.

## Open Questions

* **Should explicit mutability override `<const>`?**  An earlier version
  had a second bit, `CELL_FLAG_EXPLICITLY_MUTABLE`, so a MUTABLE value
  composed into a loop body would stay mutable.  It was removed: its
  meaning was hard to pin down (when should it stop protecting?), and
  quoting or writing MUTABLE in the composed code does the same job.
  Today a `<const>` parameter always sets the bit.

* **Can the bit be reused?**  Header bits are scarce, and the comment on
  `CELL_FLAG_CONST` suggests types where constness means nothing (such as
  actions) might use it for something else.  The catch is that a type
  like INTEGER! might gain a mutable form someday.

## Where to Read More

| File | What's there |
|---|---|
| `%struct-cell.h` | `CELL_FLAG_CONST`. |
| `%struct-feed.h` | `FEED_FLAG_CONST`, and why it's the same bit. |
| `%sys-feed.h` | `Prep_At_Feed()` and the values copied out of a feed, plus the HOLD. |
| `%cell-parameter.h` | `PARAMETER_FLAG_CONST`, set by `<const>`. |
| `%sys-protect.h` | The series-level bits, `Ensure_Mutable()` and `Known_Mutable()`. |
| `%cell-list.h` | `Cell_Array()` and `Cell_Array_Ensure_Mutable()`, a typical pair. |
| `%c-extras.h` | `MUTABLE_IF_C`, `CONST_IF_C` and `CONSTABLE`. |
| `%needful-const.hpp` | `needful_mirror_const_t` and the other const helpers. |
