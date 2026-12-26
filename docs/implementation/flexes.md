---
layout: default
title: Flexes
parent: Implementation
nav_order: 2
permalink: /docs/implementation/flexes/
---

# Flexes

A **Flex** is a [Stub](/docs/implementation/cells-and-stubs/) that owns a
resizable run of same-sized items.  It's the data behind every series:
the cells of a BLOCK!, the bytes of a BLOB!, the UTF-8 of a TEXT!.  It's
also used inside the interpreter for lists of pointers, hash tables, and
the stacks the garbage collector and the molder keep.

Revolt's Flex descends from R3-Alpha's `REBSER`, which was the type of
everything: a series of bytes, of wide characters, and of values were all
the same C type, told apart at runtime.  Revolt splits that into a family.
`Flex` is the general resizable case, and its subclasses say what the items
are:

| Type | Items | Used for |
|---|---|---|
| `Binary` | bytes | BLOB! |
| `Strand` | UTF-8, ending in `'\0'` | TEXT!, and the other string types |
| `Symbol` | UTF-8, interned | the spellings of words |
| `Array` | Cells | blocks, groups, object variables, function details... |

A Stub that needs an identity but never grows, such as an API handle,
doesn't have to be a Flex at all.

When the interpreter is compiled as C++, these are classes: `Strand`
derives from `Binary`, `Symbol` from `Strand`, and all of them from
`Flex`.  So passing a `Binary*` where an `Array*` is expected is a compile
error, and a `Strand*` can go wherever a `Binary*` can.  In C they're all
just `Stub`, so the distinction costs nothing.

## Width Comes From the Flavor

A Stub's second byte is its **flavor** (see [the
header](/docs/implementation/cells-and-stubs/#the-header)), and for a
Flex the flavor decides how wide each item is.  The flavors are numbered
in groups, so the common questions are one comparison:

| Flavors | Width | Test |
|---|---|---|
| `FLAVOR_SOURCE` through `FLAVOR_CELLS` | one Cell | `flavor <= MAX_FLAVOR_HOLDS_CELLS` |
| `FLAVOR_KEYLIST` through `FLAVOR_DISPATCHERTABLE` | a pointer, or a small struct | (in between) |
| `FLAVOR_BINARY` through `FLAVOR_API_ALLOC` | 1 byte | `flavor >= MIN_FLAVOR_BYTESIZE` |
| `FLAVOR_NONSYMBOL` and `FLAVOR_SYMBOL` | 1 byte, UTF-8 | `flavor >= MIN_FLAVOR_STRAND` |

The width isn't stored anywhere.  `Wide_For_Flavor()` works it out each
time, which is cheap given the grouping.

## Three Ways to Hold Content

A Stub's content area is the size of one Cell.  A Flex uses it in one of
three ways:

* **Dynamic.**  The content area holds a pointer to separately allocated
  memory (`data`), how many items are in use (`used`), how many fit from
  `data` to the end of the allocation (`rest`), and a fourth slot
  (`bonus`).
* **Small, in the Stub.**  A short run of bytes or pointers lives right in
  the content area, and its length is kept in a byte of the Stub's
  **info** slot.  On a 64-bit system, that's up to 31 bytes of a string
  (one byte is held back for the `'\0'`).
* **Singular.**  An Array of zero or one Cell keeps the Cell in the content
  area.  There's no room for a length, so a poisoned Cell means the length
  is 0 and any other Cell means 1.

A Flex that becomes dynamic stays dynamic, even if it later shrinks
enough to fit back in the Stub.

## Inside a Dynamic Allocation

![One allocation split into four parts, left to right.  The bias: units removed from the head.  Then the used content, starting where the data pointer points.  Then the tail reserve: one unit, holding a null terminator in this picture.  Then spare capacity.  The rest spans from the data pointer to the end of the allocation.](/assets/images/implementation/flex-allocation.svg)

* **bias** is room at the start of the allocation that used to hold
  content.  Removing items from the head of a Flex usually just moves the
  `data` pointer forward and adds to the bias, so `take` from the front
  of a long block doesn't move the rest of the block.
* **used** is the length, in items.
* **reserve** is room kept past the content for a terminator.  Which
  Flexes need it is covered below.
* **spare** is capacity not yet used.

`rest` counts from `data` to the end of the allocation, so it includes the
reserve and the spare but not the bias.  Allocations don't record their
own size, so `Flex_Total()` works it out when the memory is freed: bias
plus rest, times the width.

The bias isn't allowed to grow without limit, since it's memory the tail
can't use.  Removing from the head is absorbed by the bias only while the
bias stays under `MAX_FLEX_BIAS` (4096 items) and isn't more than the
capacity left after the removal.  Otherwise, what's left of the content
slides back to the start of the allocation, which gives the bias back.  A
Flex that's emptied always gets its whole allocation back this way, with
nothing to move.

The bias is kept in the `bonus` slot.  A varlist (an object's variables)
uses `bonus` for its keylist, so varlists are never biased.

## The Tail

Revolt doesn't terminate most Flexes.  An Array is walked from its head to
its tail position, not until it hits an end marker.  (R3-Alpha ended every
Array with an END value.  Red's series work like Revolt's.)  But some
Flexes need something past their content, so they keep **reserved** room
for it:

| Flex | Reserve | Holds |
|---|---|---|
| Strand | 1 byte | `'\0'`, so the UTF-8 can be handed to C as a string |
| Binary | 1 byte | room for a `'\0'`, in case it's aliased as text later |
| dynamic Array | 1 Cell, checked builds only | a poisoned Cell, to catch reading past the end |
| anything else | none | |

`Tail_Reserve_For_Flavor()` is the one place this is decided.  Allocation
adds the reserve on top of whatever capacity was asked for, so callers
only ever ask for the room their content needs.

The tail is in one of two states:

* **Terminated** means the tail holds what its invariant asks for: `'\0'`
  in a Strand, and in checked builds a poison byte in a Binary and a
  poisoned Cell in a dynamic Array.  This is what
  `Term_Flex_If_Necessary()` writes and `Assert_Flex_Term_If_Needed()`
  checks.
* **Poisoned** is the same, except that a Strand gets the poison byte too.
  It's for code that sets a Strand's size, writes the bytes itself, and
  then terminates it (usually with `Term_Strand_Len_Size()`, which also
  updates the length in codepoints).  The poison byte is there so that
  forgetting the last step shows up in a checked build.

The memory routines (expanding, removing, reallocating) always leave the
tail terminated, so the code that calls them doesn't have to.

### Setting the Length

There are four ways to set the length, and they differ only in the tail
they leave:

| Routine | For | Tail |
|---|---|---|
| `Set_Flex_Len()` | any Flex except a Strand | terminated |
| `Term_Flex_Used()` | any Flex, a Strand's codepoint count left to the caller | terminated |
| `Set_Flex_Used()` | byte code that writes its own terminator | poisoned |
| `Set_Flex_Used_Internal()` | the memory routines | untouched |

`Set_Flex_Len()` refuses a Strand, because a Strand has two lengths that
must agree: its size in bytes (`used`) and its length in codepoints.  The
string code changes both together.

## Making Room

Every insertion goes through `Expand_Flex_At_Index_And_Update_Used()`,
which opens a gap of some number of items at some index, in one of three
ways:

![Three rows, each showing a Flex before and after inserting two items.  First, at the head when the bias has room: the data pointer moves back into the bias and nothing moves.  Second, when the allocation has room: the content after the index slides along.  Third, when there's no room: the Flex moves to a new allocation 1.5 times its old capacity, and the gap opens as the content is copied over.](/assets/images/implementation/flex-insert-paths.svg)

Appending is the same thing with the index at the tail.

When a Flex has to move, `Grown_Flex_Capacity()` gives it the larger of
what it needs and 1.5 times its old capacity.  Growing in proportion to
the capacity makes a long run of appends cost a constant amount per
append on average, however many Flexes are growing at once.  Small
allocations get some extra room on top of that, because they come from
pools of fixed-size units (below).

The move itself is `Reallocate_Flex()`, which is the only code that
moves a Flex to a new allocation.  Besides growing, it's used to shrink
the mold buffer after a very large mold, and to rebuild a map's hash table
at a new size.  If the allocation fails, the Flex is left exactly as it
was.

Removing items is the mirror image, without the reallocation: from the
head it's the bias (above), and anywhere else the content after the
removed items slides back.

Several internal Flexes are used as plain stacks of pointers or small
structs, such as the list the GC uses to mark arrays without recursing.
`Push_Uninitialized_Unit_To_Flex()` is the shared "make room for one more
and give me its address" for all of them.

## Where the Memory Comes From

Data allocations come from the same kind of pools as Stubs and Cells: free
lists of fixed-size units, with sizes that are multiples of a Cell up to 32
Cells, then 1K to 4K.  A request rounds up to the smallest pool that fits,
and anything bigger than the largest pool is allocated at its exact size
from the system.  `Flex_Data_Alloc()` makes the choice, and then sets
`rest` from the size it actually got, so a Flex can use all of its pool
unit.

Since freeing works out the allocation's size from `Flex_Total()`, the
size has to be an exact multiple of the width, or the memory would go back
to a pool that's too small.  Every width is a power of 2 no bigger than a
Cell, so it divides every pool size, and checked builds assert it on every
allocation.

Each allocation also counts against the garbage collector's budget.  When
enough memory has been allocated since the last collection, the next
evaluation step runs one.

A Flex that the GC doesn't manage yet is **tracked**: `Make_Flex()` adds it
to a list, so that if an error unwinds past the code that made it, it can
be found and freed.  `Make_Untracked_Flex()` skips that, for the few
Flexes whose lifetimes are handled some other way, such as that list
itself.

## Where to Read More

| File | What's in it |
|---|---|
| `%stub-flex.h` | Bias, capacity, the tail rules, the length setters, and making a Flex. |
| `%m-series.c` | `Flex_Data_Alloc()`, removing, copying, and the termination check. |
| `%m-pools.c` | The pools, `Reallocate_Flex()`, growth, and expanding. |
| `%stub-binary.h` | Binary. |
| `%stub-strand.h` | Strand: sizes and lengths, and the bookmarks that speed up indexing UTF-8 by codepoint. |
| `%stub-symbol.h` | Symbol. |
| `%stub-array.h` | Array, and preparing the Cells of a new allocation. |
| `%enum-flavor.h` | The flavors, in their groups. |
