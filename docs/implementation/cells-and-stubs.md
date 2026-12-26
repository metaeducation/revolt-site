---
layout: default
title: Cells and Stubs
parent: Implementation
nav_order: 1
permalink: /docs/implementation/cells-and-stubs/
---

# Cells, Stubs, and UTF-8

Nearly all data in the interpreter is made of two fixed-size structures:

* A **Cell** holds one value: an INTEGER!, a WORD!, a reference to a
  BLOCK!, an antiform.  Cells live inside arrays, in variables, and on
  the C stack.

* A **Stub** holds anything that needs an *identity*: the data of a
  series, the variables of an object, a symbol.  When two cells refer to
  the same block, they each hold a pointer to the same Stub.

Both start with the same pointer-sized **header**, and the first byte of
that header is arranged so that a pointer to a Cell, a pointer to a
Stub, and a pointer to UTF-8 text can all be told apart by reading one
byte.  That is what lets the C API take strings and values mixed together
in one argument list, without type tags:

```c
rebElide("poke", block, "1", value);  // strings, then a Stub-backed
                                      // value, a string, and a Cell
```

The rest of this page goes through the layout, the byte tricks, and the
checks built on them.

## Two Fixed Sizes

A Cell is four platform pointers: 16 bytes on a 32-bit system, 32 bytes
on a 64-bit one.  It is always aligned to 64 bits, so that a payload can
hold a 64-bit integer or a `double` even on 32-bit platforms.

![A Cell is four pointers: header, extra, and a two-pointer payload.  A Stub is eight: header, link, a Cell-sized content, info and misc.  The content is either dynamic (data, used, rest, bonus, with data pointing to separately allocated memory) or fixed (one whole Cell).](/assets/images/implementation/cell-and-stub.svg)

* **header**: the type, the quoting level, and flags (see below).
* **extra**: whatever the type needs.  For many types it's a *binding*,
  a pointer to the context the value takes its meaning from.
* **payload**: two pointers' worth, usually used as two separate slots
  ("split").  A BLOCK! keeps a Stub pointer in one and its index in the
  other; an INTEGER! uses the whole payload for a 64-bit number.

A Stub is eight platform pointers, exactly two Cells' worth.  Its
**content** is the size of one Cell, and is used one of two ways.  A
series whose contents don't fit is *dynamic*: the content records where
the memory is, how much is used, and how much remains.  A series
with zero or one element doesn't need any separate memory at all: the
element lives right in the Stub.  The same trick holds short strings.
**link**, **misc** and **info** are general-purpose slots that each kind
of Stub assigns its own meaning to (a symbol's info holds its built-in
id, for instance).  Stubs that hold a series are called
[Flexes](/docs/implementation/flexes/).

Because a Stub is exactly two Cells long, the Stub pool can also hold
**pairings**: two Cells side by side, used for values made of two values,
such as a PAIR! or a two-element path or tuple.  They're told apart from
Stubs by the header (below).

Fixed sizes are what make allocation cheap.  Cells and Stubs come from
pools of same-sized units, so allocating is popping a free list and the
garbage collector can sweep a pool by walking it unit by unit, looking at
the first byte of each to see what it is.

## The Header

The header is one pointer-sized integer, but it is designed as bytes.
On every platform, the **first byte** means the byte at the lowest
address, the one a `char*` to the structure would read first:

![The four bytes of a header.  A Cell has the BASE byte, then the heart with a sigil in its top two bits, then the lift, then cell flags.  A Stub has the BASE byte, then its flavor, then stub flags.  The BASE byte's bits, from 0x80 down: BASE, UNREADABLE, GC_ONE, GC_TWO, CELL, MANAGED, ROOT, MARKED.](/assets/images/implementation/header-bytes.svg)

(On 64-bit systems the upper half of the header is currently unused.)

The flags are defined with macros that know the platform's byte order
(`FLAG_LEFT_BIT(n)`, `FLAG_SECOND_BYTE(b)` and so on, in `%sys-flags.h`).
They produce ordinary integer constants, so a whole header can still be
written in one instruction:

```c
cell->header.bits = BASE_FLAG_BASE | BASE_FLAG_CELL
    | FLAG_HEART(HEART_WORD) | FLAG_LIFT_BYTE(KIND_WORD) | ...;
```

...while code that only needs one byte reads that byte, wherever it
landed.  Reading a byte through an `unsigned char*` is always allowed
in C, so none of this breaks the strict aliasing rules.

## The First Byte

The first byte is shared by Cells and Stubs (and a few other structures,
below).  Each bit has a job (the lower half of the picture above):

| Bit | Name | Meaning |
|---|---|---|
| `0x80` | BASE | Always set in a Cell or Stub. |
| `0x40` | UNREADABLE | Set when the contents must not be read (freed, or deliberately write-only). |
| `0x20` | GC_ONE | Cell: "don't mark payload slot one".  Stub: "do mark **link**".  See [Marking](#marking-without-a-switch). |
| `0x10` | GC_TWO | Cell: "don't mark payload slot two".  Stub: "do mark **misc**". |
| `0x08` | CELL | Set for a Cell; clear for a Stub. |
| `0x04` | MANAGED | The garbage collector owns this. |
| `0x02` | ROOT | An API handle, or other root the GC must start from. |
| `0x01` | MARKED | Used by the GC while marking. |

### Telling Them Apart From UTF-8

UTF-8 encodes each character as one to four bytes, and the first byte of
a character is never in certain ranges.  The layout puts every Cell and
Stub state into exactly those ranges:

![A 16 by 16 grid of all first byte values.  00 to 7F and C2 to F4 can start UTF-8 text.  80 to BF are readable Stubs where the CELL bit is clear and readable Cells where it is set.  C0, C1, F5, F6 and F7 are reserved states, and F8 to FF are unreadable Cells.](/assets/images/implementation/first-byte-map.svg)

| First byte | In UTF-8 | In the interpreter |
|---|---|---|
| `00`-`7F` | ASCII.  (`00` is the empty string.) | -- |
| `80`-`BF` | Never starts a character. | A readable Cell or Stub, depending on the CELL bit. |
| `C0`, `C1` | Never appears at all. | A Stub being freed while references to it remain. |
| `C2`-`F4` | Starts a 2, 3 or 4 byte character. | -- |
| `F5` | Never appears. | A Level (an evaluation in progress). |
| `F6` | Never appears. | A free unit in a pool. |
| `F7` | Never appears. | "Wild": out-of-band signals.  Followed by a zero byte, it's END. |
| `F8`-`FF` | Never appears. | An unreadable Cell. |

So a readable Cell or Stub, the common case, always starts `10xxxxxx`,
which can't begin UTF-8 text.  That's why the BASE bit is always set and
the UNREADABLE bit is clear in a live value: the rest of the byte (GC
bits, CELL, MANAGED, ROOT, MARKED) can then take any combination at all.

The unreadable states have to be squeezed into what's left.  An
unreadable Cell always sets both GC bits along with UNREADABLE and CELL,
which gives `11111xxx`: illegal in UTF-8, and still free to carry any
MANAGED, ROOT and MARKED bits it had before.

The function that reads all this is `Detect_Rebol_Pointer()` in
`%sys-base.h`.  The common cases take one or two tests:

```c
Byte b = FIRST_BYTE(p);

if (not (b & 0x80))      // 0xxxxxxx
    return DETECTED_AS_UTF8;

if (not (b & 0x40))      // 10xxxxxx: readable Cell or Stub
    return (b & 0x08) ? DETECTED_AS_CELL : DETECTED_AS_STUB;

...                      // 11xxxxxx: the rarer states, by range
```

The API's END marker shows the same idea from the other side.  `rebEND`
is the two-byte C string `"\xF7"`: its first byte is the "wild" byte and
its second is the string's terminating zero, so it costs nothing to
write and is detected like any other pointer.

### Testing Every Byte

An encoding like this is easy to get subtly wrong, and wrong in a way
that only shows up for unusual text.  So when a checked build starts up,
it runs all 256 possible first bytes through `Detect_Rebol_Pointer()`
and checks that every byte that can start a UTF-8 character is detected
as UTF-8, and every other byte as the state it's assigned to.

This check exists because of a real bug.  `F4` starts the four-byte
encodings of characters from U+100000 to U+10FFFF, but a bit test that
was meant to separate `F0`-`F4` from `F5`-`F7` only covered
`F0`-`F3`.  A string passed to the API starting with one of those
characters would have been treated as a pointer to a Stub.  A test of a
few sample pointers never noticed; a test of all 256 bytes can't miss it.

## The Second and Third Bytes: Heart and Lift

In a Cell, the second byte is the **heart**: what kind of payload the
Cell holds (a WORD!'s symbol, an INTEGER!'s number...).  Its top two bits
hold the value's [Sigil](/docs/datatypes/decorated/), if any.

The third byte is the **lift**.  It records what has been done *to* the
heart: whether it's quoted and how many times, whether it's a
[quasiform](/docs/datatypes/quasiform/), whether it's an
[antiform](/docs/datatypes/antiforms/).  Its values are laid out in
ranges:

| Lift | Meaning |
|---|---|
| 0 | A type from an extension (no built-in heart). |
| 1 - 3 | A Sigil'd value: `^x`, `@x`, `$x`. |
| 4 - 63 | A plain value: the lift byte equals the heart. |
| 64 | A quasiform. |
| 65 - 192 | Quoted 1 to 64 times.  The low bit says whether the thing quoted is a quasiform, so each level of quoting adds 2. |
| 193 - 201 | Antiforms: the stable ones first, then the unstable ones. |
| 202 - 205 | "Bedrock" states, found only in the storage of variables. |

This makes the answer to "what type is this?" a single byte read.  A
plain BLOCK! has a lift of 32 (its heart); quote it once and the lift
becomes 65 while the heart stays 32.  Code that cares about the
underlying payload reads the heart; code that cares about the value's
type reads the lift; neither has to walk through layers of wrapping.

[Isotopes](/docs/concepts/isotopes/) explains what these forms mean in
the language, and which antiforms are stable.

## Subclasses That Cost Nothing

The language rules say which forms may go where.  An array element can't
be an antiform; a variable can hold a stable antiform but not an
unstable one; only the storage slot of a variable can hold a bedrock
state (such as an alias for another variable, or an accessor).

Because of the lift byte's layout, each of those rules is one comparison:

![The lift byte ranges from 0 to 205.  Element covers 0 to 192, Stable extends that through the stable antiforms to 197, Value through the unstable antiforms to 201, and Slot through the bedrock states to 205.](/assets/images/implementation/lift-ranges.svg)

The C build has one Cell structure.  The C++ build makes these ranges
into types (`Element`, `Stable`, `Value`, `Slot`), each a subclass of
the one that can hold more.  Being subclasses, the conversions that are
always safe happen automatically: an `Element*` can be passed where a
`Value*` is expected, because every element is a valid value.  The
conversions that might not be safe need a cast:

```c
void Print_Element(const Element* e);

Value* v = ...;
Print_Element(v);                       // compile error: might be an antiform
Print_Element(As_Element(v));           // OK: a cast, checked at runtime
```

The structures are identical, so none of this changes the code that's
generated.  What the C++ build adds is checking:

* **At compile time**, a function that takes `Element*` can't be handed
  something that might be an antiform without a visible cast.  Copying a
  `Value` into an `Element` slot doesn't compile either.

* **At runtime**, in checked builds, every cast to one of these types
  compares the lift byte against the range for that type, so a wrong
  claim fails at the cast instead of somewhere later.  (This uses the
  hookable casts from [Needful](https://needful.metaeducation.com/cast).)

The casts are also restricted to *Cell to Cell* changes.  `As_Element()`
won't accept a `void*` or a byte pointer; turning raw memory into a Cell
has to be written out as an ordinary cast, so it stands out.

## Marking Without a Switch

The garbage collector visits every live Cell, and most of them need
nothing marked: an INTEGER! or a DECIMAL! refers to no other memory.  Rather
than look up the Cell's type to find out what to mark, the GC reads two
header bits:

* GC_ONE set means "payload slot one doesn't hold something to mark."
* GC_TWO set means the same for slot two.

They're stated in the negative on purpose.  An unreadable Cell needs both
bits set to stay in the `11111xxx` range that can't be mistaken for
UTF-8, and "mark nothing" is exactly right for an unreadable Cell.

The **extra** slot doesn't need a bit: the built-in hearts are numbered
so that all the types whose extra holds a binding come in one range,
and testing the heart against a boundary answers it.

Stubs use the same two bits, but in the positive sense: GC_ONE means
"mark **link**" and GC_TWO means "mark **misc**".  (A Stub's first byte
never needs to look unreadable in that way, since a freed Stub is
overwritten with one of the reserved bytes.)  A flag elsewhere in the
header does the same for **info**.

## States Around a Value

Several header states mean "there is no value here, yet or any more."
They differ in what they protect against:

| State | Header | Used for |
|---|---|---|
| Erased | all zero bits | A Cell about to be initialized.  Zeroed memory (from `memset()`, or C globals) is already erased, so it costs nothing. |
| Unreadable | `11111xxx` | A Cell that may be written but not read, keeping its MANAGED and ROOT bits. |
| Poisoned | `0x40` | A Cell that may be neither read nor written, such as the unused slot of an empty singular array. |
| Free | `F6` | A pool unit that isn't in use. |
| Diminished | `C0`, `C1` | A Stub whose data has been freed but which something may still point to, until the GC can tidy those references. |

Erased and poisoned Cells are the two states the UTF-8 detection *can't*
distinguish: an erased Cell's first byte is the same as an empty string,
and a poisoned one is an ASCII `@`.  Neither is ever handed to the API,
and checked builds verify Cells are readable before reading them.

## Where to Read More

| File | What's in it |
|---|---|
| `%struct-base.h` | The first byte: each bit, and the reserved byte values. |
| `%sys-base.h` | `Detect_Rebol_Pointer()`, and the pool allocator. |
| `%sys-flags.h` | The byte-order-aware flag macros. |
| `%struct-cell.h` | The Cell structure, the heart and lift bytes, and the cell flags. |
| `%sys-cell.h` | Erasing, poisoning, copying, and the `As_Element()` family. |
| `%struct-stub.h` | The Stub structure and the stub flags. |
| `%sys-stub.h` | Flavors, singular Stubs, and Stub allocation. |
| `%casts/cast-cells.hpp` | The runtime checks behind casts to the Cell types. |
