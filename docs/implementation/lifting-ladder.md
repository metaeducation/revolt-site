---
layout: default
title: The Lifting Ladder
parent: Implementation
nav_order: 5
permalink: /docs/implementation/lifting-ladder/
---

# The Lifting Ladder

Every Cell has a **lift byte**.  The language-level idea it implements is
the [lifting ladder](/docs/concepts/isotopes/#the-lifting-ladder): a value
can be quoted any number of times, it may be a quasiform, and some types
have an antiform.  Underneath the ladder is one more level, **bedrock**,
which only the storage of a variable can hold.

This page is about how all of that fits in one byte, and why it's arranged
so that the question asked most often, "what kind of thing is this?", is a
single byte read.

## One Byte for the Kind

[Cells and Stubs](/docs/implementation/cells-and-stubs/#the-second-and-third-bytes-heart-and-lift)
introduces the two type bytes in a Cell's header:

* The **heart** byte says how to read the payload: a WORD!'s symbol, an
  INTEGER!'s number, a BLOCK!'s array.  Its top two bits hold the
  [Sigil](/docs/datatypes/decorated/), if any.

* The **lift** byte says what has been done to it: quoted, quasi,
  antiform, or bedrock.

The obvious design is for the lift byte to hold only that: a small number
for "antiform", "plain", "quasi", "quoted once" and so on, with the type in
the heart.  Revolt used that design for years.  Under it, a question like
"is this a null?" means checking three things: that the lift says
antiform, that the heart says WORD!, and that the word's symbol is `null`.
"Is this a quoted value?" or "is this a stable antiform?" each need their
own combination.

The current design instead gives every distinct *kind* of value its own
lift byte value, so `Kind_Of()` is the byte itself:

| Lift byte | Kind |
|---|---|
| 0 | A type from an extension (its real type is stored elsewhere in the Cell). |
| 1 - 3 | A plain value with a Sigil: `^x` (1), `@x` (2), `$x` (3). |
| 4 - 63 | A plain value without a Sigil.  The lift byte equals the heart, so a plain BLOCK! has 32 in both. |
| 64 | Any quasiform. |
| 65 - 192 | Quoted 1 to 64 times. |
| 193 - 197 | Stable antiforms, one value per type: null (193), okay (194), CLASS!, SPLICE!, KIND!. |
| 198 - 201 | Unstable antiforms: TRASH!, ACTION!, VOID!, PACK!. |
| 202 - 205 | Bedrock: hole, alias, drain, accessor. |

The table is generated from `%types.r` by `%make-types.r`, which puts the
values in this order on purpose.  That order turns the tests the
interpreter makes most often into one comparison:

```c
// (simplified from the real definitions)
#define Is_Null(v)            (Kind_Of(v) == KIND_LOGIC_NULL)
#define Is_Cell_Stable(v)     (Kind_Of_Raw(v) <= MAX_KIND_STABLE)
#define Is_Antiform(v)        (Kind_Of_Raw(v) >= MIN_KIND_ANTIFORM)
#define Is_Quoted(v)          (Kind_Of_Raw(v) > MAX_KIND_NOQUOTE_QUASI_OK)
#define Is_Bedrock(v)         (Kind_Of_Raw(v) >= MIN_KIND_BEDROCK)
```

The null test is the one that matters most.  NULL is the only falsey
value, so every `if`, `any`, `all` and `default` asks it.

The same order makes the Cell subclasses described in Cells and Stubs
cheap to check.  Each one accepts a prefix of the range:

![The lift byte ranges from 0 to 205.  Element covers 0 to 192, Stable extends that through the stable antiforms to 197, Value through the unstable antiforms to 201, and Slot through the bedrock states to 205.](/assets/images/implementation/lift-ranges.svg)

## Moving Along the Ladder

Quoting and lifting are arithmetic on the byte.

**Quoting adds 2.**  The quoted range starts just above 63 and steps by
two.  The low bit says whether the thing being quoted is a quasiform, so
`'x` is 65 and `'~x~` is 66, `''x` is 67 and `''~x~` is 68.  Counting the
quotes is a subtraction and a shift:

```c
return (Byte_From_Kind(Kind_Of_Raw(v)) - NOQUOTE_63) >> 1;
```

To quote a plain value, its lift byte is first set to 63 and then 2 is
added.  A quasiform is already 64, so adding 2 keeps its low bit clear.

**Unquoting subtracts 2.**  If that lands on 63, the value is plain again,
and the byte has to go back to the value's own kind.  That kind is still
in the heart byte, which quoting never touches: the Sigil if there is one,
otherwise the heart.

**Lifting** (the LIFT operation, and what the interpreter does whenever it
needs to put any value somewhere only Elements may go) is quoting, except
that an antiform becomes a quasiform:

```c
INLINE Dual* Lift_Cell(Value* v) {
    if (Kind_Of_Raw(v) < MIN_KIND_ANTIFORM)
        return As_Dual(Quote_Cell(As_Element(v)));  // non-antiform -> quoted

    assert(Kind_Of_Raw(v) < MIN_KIND_BEDROCK);
    Tweak_Cell_Lift_Byte(v, KIND_QUASIFORM);  // unstable+stable become quasi
    return As_Dual(v);
}
```

All antiforms lift to the single value 64, which is possible because the
heart still says what type it is.  Going the other way, from quasiform to
antiform, picks the antiform's own value from its heart (a WORD!
quasiform becomes 193 or 194 depending on whether it's `~null~` or
`~okay~`, a GROUP! becomes PACK! at 201, and so on).  Types with no
antiform refuse.

## What It Costs

The kind is stored twice in plain values: once in the heart and once in
the lift byte.  In release builds nothing checks they agree.  In checked
builds `Kind_Of()` checks that the two bytes agree, and that each antiform
value has the heart it should (193 must be a WORD!, 201 a GROUP!, and so
on).  `Tweak_Cell_Lift_Byte()` checks the same when the byte is written,
which is why code doesn't assign the byte directly.

Quoting is limited to 64 levels.  That's a real limit, but code that needs
more than a few levels of quoting is better off with a different
representation anyway.

Finally, the hearts are limited to 60 (4 through 63), and about half of
those are used.  Extension types share kind 0 and keep their real type
elsewhere in the Cell.

Whether this is faster depends on the compiler.  A modern optimizer can
sometimes reuse the result of one test for the next, which narrows the
gap.  In the timings that led to this layout, it beat the
separate-bytes design, and the single-byte null test made the clearest
difference.

## Bedrock

A variable's value is stored in a Cell called a **Slot**.  Usually the
Slot holds the value itself.  But sometimes a variable needs to be
something no value can represent:

| Bedrock state | Lift byte | Heart | What it means |
|---|---|---|---|
| **hole** | 202 | PARAMETER! | An argument in a FRAME! that hasn't been given yet. |
| **alias** | 203 | WORD! or TUPLE! with `^` | This variable is another variable. |
| **drain** | 204 | RUNE! (space) | Writes are thrown away, as in `for-each _ [...]`. |
| **accessor** | 205 | FRAME! | A function to run to get or set the value. |

The hole is the clearest case for why these can't be values.  An argument
nobody has filled in has to read as NULL, so that `default` and `if` treat
it as unset.  But it also has to be distinguishable from an argument that
was set to NULL on purpose, so that a missing argument gives a "missing
argument" error instead of a type error.  Every value that was tried for
this (NULL, a void, the parameter as an antiform) collided with something
a caller might want to pass.  [FRAME!](/docs/datatypes/frame/#why-a-hole-has-to-be-something-else)
tells the story from the language side.  The answer was a state that sits
underneath values, where no expression can produce it:

```
>> f: make frame! append/

>> f.series
== \~null~\  ; antiform (logic!)

>> hole? $f.series
== \~okay~\  ; antiform (logic!)

>> f.series: null
== \~null~\  ; antiform (logic!)

>> hole? $f.series
== \~null~\  ; antiform (logic!)
```

An alias is the other one that's easy to see:

```
>> x: 1020
== 1020

>> y: alias $x
== \~(^x)~\  ; antiform (pack!)

>> y: 304
== 304

>> x
== 304
```

### Slots Are Like Symbolic Links

Adding bedrock was like adding symbolic links to a filesystem that had
none.  Before, any code could read a variable by looking at its Cell, and
write one by copying bits over it.  Now the Cell might say "the value is
somewhere else" or "run this function", and code that reads or writes the
bits directly gets it wrong.

So the C++ build makes `Slot` a type of its own.  It's the base class of
`Value`, since it can hold everything a Value can plus bedrock (the full
chain is `Cell`, `Slot`, `Param`, `Value`, `Stable`, `Element`, `Dual`,
each holding less than the one before).  Ordinarily a pointer to a base
class can be written through by any routine that writes a derived class,
since what it writes is a legal thing for the base to hold.  `Slot` is
exempt from that: none of the ordinary Cell routines accept a `Slot*`, so
you can't call `Kind_Of()` on one or `Copy_Cell()` into one.
Reading and writing go through routines that understand bedrock and, for
an accessor, run the function.  (Some older C code still reaches into
Slots directly.  The plan is for TWEAK, below, to be the only code that
has to know about bedrock.)

There's one exception.  A Slot that has just been created holds nothing
yet, so it can't hold an indirection that a write would skip.  The output
parameter wrappers in [Needful](https://needful.metaeducation.com),
`Init()` and `Sink()`, mark a target that's about to be overwritten
completely.  So any routine that can initialize a `Value` can be handed an
`Init(Slot)`, while a plain `Slot*` is refused:

```c
Init_Integer(Append_Context(context, symbol), 1020);  // OK: an Init(Slot)
Init_Integer(existing_slot, 1020);                    // compile error
```

Needful does this with a trait.  `Slot` declares
`MayUseIndirectEncoding`, which turns off the usual rule that a routine
writing a derived class may be handed its base class.  The two wrappers
override the trait, because they mean the old contents don't matter.

## Duals

Usermode code needs a way to see and set bedrock too: to make an alias, to
install an accessor, to ask whether a field is a hole.  But bedrock can't
be a value, so there's nothing for a function to return.

The answer is to shift everything up one rung.  A **Dual** is an Element
in which:

* A **lifted** form (quoted or quasi) means an ordinary value, the one you
  get by unlifting it.
* A **plain** form means a bedrock state, of the kind its heart suggests:
  a plain FRAME! is an accessor, a plain PARAMETER! is a hole.

![What a variable's Slot can hold, the Dual that represents it, and what GET sees.  An accessor is a plain FRAME! as a Dual, an alias of x is the metaform ^x, a hole is a plain PARAMETER!.  The antiform null becomes the quasiform ~null~, and the integer 1020 becomes the quoted '1020.](/assets/images/implementation/lift-duals.svg)

Converting between bedrock and its Dual is just a change to the lift byte:
the heart and payload stay where they are.  Reading bedrock as a Dual sets
the lift byte to the plain kind; `Coerce_To_Bedrock()` goes the other
way, checking that the heart is one that has a bedrock meaning.

**TWEAK** is the operation that speaks Duals.  GET and SET work on values
and never see bedrock; TWEAK takes and returns Duals, so it sees
everything:

Passing `^void` as the Dual means "just read":

```
>> x: 1020
== 1020

>> tweak $x ^void
== '1020
```

The result is quoted, so it's an ordinary value: 1020.  Writing a lifted
value is the same as setting the variable, and TWEAK returns the Dual it
wrote:

```
>> tweak $x lift 304
== '304

>> x
== 304
```

Reading an alias gives a plain form, so it's bedrock:

```
>> y: alias $x
== \~(^x)~\  ; antiform (pack!)

>> tweak $y ^void
== ^x
```

So `tweak $var lift value` is `set $var value`, and the plain forms are
how you write bedrock.  GET, SET, PICK and POKE are all built on TWEAK.

A Dual can also travel as the result of a function.  A PACK! normally
holds its items lifted, so a pack holding one *plain* item can't be
mistaken for a pack of values.  That's what ALIAS returns, which is why
`y: alias $x` above displayed a pack, and assigning it to a variable
installs the bedrock inside.

## Open Questions

* **What should TWEAK do when the Slot already holds bedrock?**  The
  simplest rule, and probably the right one, is that writing a plain form
  replaces whatever bedrock was there, while writing a lifted form goes
  through it (to the aliased variable, or the setter).

* **Accessors are called on every read.**  There's no cache of the last
  value, because only the function knows where the real storage is, if
  there is any.

* **Is the layout worth its cost?**  It's tuned for the tests above, and
  makes the generator and the debug checks more complicated.  If a
  simpler layout measured the same, the simpler one should win.

## Where to Read More

| File | What's there |
|---|---|
| `%types.r` | The list of types and antiforms, and which antiforms are unstable. |
| `tools/make-types.r` | Generates the kind numbers and the range constants. |
| `%sys-cell.h` | `Kind_Of()`, its checked version, and `Tweak_Cell_Lift_Byte()`. |
| `%cell-quoted.h` | Quoting, lifting, and the antiform and stability tests. |
| `%cell-dual.h` | The bedrock states, Duals, and `Coerce_To_Bedrock()`. |
| `%struct-value.h` | The `Slot` and `Dual` subclasses. |
| `%needful-contra.hpp` | `Init()`, `Sink()` and `MayUseIndirectEncoding`. |
