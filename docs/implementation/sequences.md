---
layout: default
title: Sequences
parent: Implementation
nav_order: 4
permalink: /docs/implementation/sequences/
---

# Sequences

PATH!, CHAIN! and TUPLE! are **sequences**: elements with a delimiter
*between* each one.

```text
lib/insert          ; a 2-element PATH!
append:dup:part     ; a 3-element CHAIN!
192.168.0.1         ; a 4-element TUPLE!
```

Historical Rebol had a pile of separate types for things that look like
sequences: REFINEMENT! for `/foo`, SET-WORD! for `foo:`, GET-WORD! for
`:foo`, plus GET-PATH!, SET-PATH! and so on.  It had `/foo` but not `foo/`,
and `foo/bar` but not `/foo/bar`.  Revolt has none of those types.  A
sequence may have a BLANK! in its first or last slot, which renders as
nothing, so all of them are ordinary sequences:

| Source | What it is |
|---|---|
| `/foo` | 2-element PATH!: blank, `foo` |
| `foo/` | 2-element PATH!: `foo`, blank |
| `foo:` | 2-element CHAIN!: `foo`, blank |
| `:foo` | 2-element CHAIN!: blank, `foo` |
| `.foo` | 2-element TUPLE!: blank, `foo` |
| `/foo/bar:` | 3-element PATH!: blank, `foo`, then the CHAIN! `bar:` |

That's simpler to explain, but done naively it's far more expensive.  A
2-element array costs a Cell, a Stub, and an allocation for two Cells: 20
platform pointers, where R3-Alpha's REFINEMENT! cost the 4 of a Cell.  Since
`foo:` appears in nearly every line of code, that was not acceptable.  Most
of this page is about how sequences avoid paying it.

## The Rules

Because a sequence is defined by what's between its elements, it has at
least two.  Some other rules shape the encodings below:

* **Sequences are immutable.**  So the two-element minimum can be checked
  once, when one is made, and nothing can later change a sequence from one
  encoding to another.  This is what makes the encodings possible at all.

* **They nest in one direction.**  A PATH! can hold CHAIN!s and TUPLE!s, and
  a CHAIN! can hold TUPLE!s, but never the other way around.  So `a.b/c.d`
  can only mean a PATH! of two TUPLE!s.

* **Element types are limited.**  WORD!, INTEGER!, TEXT!, TAG!, RUNE!,
  BLOCK!, GROUP!, FENCE! and BLANK!, and their quasiforms where those are
  legal.  Words with `<` or `>` in them aren't allowed, so a TAG! inside a
  sequence is unambiguous: `.<.>.` is a TUPLE! with the tag `<.>` in the
  middle.

* **All-blank cases are WORD!s.**  Two blanks would be `/`, `:` or `.` as a
  sequence, but those are words, so that `/` can mean divide.  (So are
  `//`, `::` and the rest.)

* **Two integers in a TUPLE! or CHAIN! are other types.**  `10.20` is a
  DECIMAL! and `10:20` is a TIME!.  The scanner builds the sequence and
  then converts it, and the conversion is called a *conflation*.  (`5.` and
  `.5` are currently errors, reserved until it's decided which they should
  be.)

Blanks are also allowed in the middle, which lets a URL scan as structure
rather than as an opaque string:

![http://example.com, drawn as a PATH! box containing three slots: a CHAIN! holding the word http and a blank, then a blank, then a TUPLE! holding the words example and com.](/assets/images/implementation/sequence-url.svg)

A URL that should stay a single item can be written in angle brackets:
`<http://example.com>`.

<!-- doctest: positive-test -->
```
p: transcode:one "http://example.com"
assert [path? p, 3 = length of p]
assert [chain? first p, blank? second p, tuple? third p]

assert [decimal? transcode:one "10.20", time? transcode:one "10:20"]
assert [word? transcode:one "/", word? transcode:one "//"]
```

## Five Encodings

Since a sequence can't change, there's no need for it always to be an
array.  The Cell for a sequence uses whichever of five forms fits its
contents, and code never asks for a pointer to its elements: it asks for
element N, and gets a copy.

![Five rows, each showing a sequence Cell's four slots (header, binding, payload 1, payload 2) and what payload 1 points to, with the size on 64-bit builds at the right.  192.168.0.1 keeps its bytes in the payload: 32 bytes, no allocation.  foo colon points to the symbol foo: 32 bytes, the same as a WORD!.  Group a b colon points to the group's own array, whose mirror byte remembers it was a GROUP!: 32 bytes plus the group's array.  a.b points to a pairing of two Cells: 96 bytes.  a/b/c points to a frozen array Stub holding three Cells.](/assets/images/implementation/sequence-encodings.svg)

**Bytes in the Cell.**  Historical Rebol's TUPLE! was a run of small
integers packed into a Cell, for versions and IP addresses and colors.
That survives as an optimization: a sequence of integers from 0 to 255
keeps a count and the bytes in the Cell's payload, up to 15 on 64-bit
builds and 7 on 32-bit.  No allocation.

**Wordlike.**  When one element is a blank and the other is a WORD!, the
Cell is a WORD! Cell with a different heart.  Its payload points to the
word's symbol, exactly as the WORD! would, and one header bit,
`CELL_FLAG_LEADING_BLANK`, says which end the blank is at.  So `foo:`,
`:foo`, `/foo`, `foo/`, `.foo` and `foo.` cost the same as `foo`: 32 bytes
on a 64-bit build, and no allocation.  This is the important one.

**A list with a blank.**  `(a b):` and `:[x y]` are a list and a blank.
The list already has an array, so the Cell points at that array directly,
the way the GROUP! or BLOCK! Cell would.  The array's info has a spare
byte, the *mirror byte*, which records which kind of list it was.  Making
`(a b):` from `(a b)` allocates nothing.  The exception is an array that's
already being used as one kind of list somewhere and is now wanted as
another (possible with AS): its mirror byte is taken, so the sequence falls
back to a pairing.

**Pairing.**  Any other 2-element sequence, like `a.b` or `foo/[bar]` or
`foo.bar:`, points to a *pairing*: two Cells allocated together, the same
size as a Stub.  That's 12 platform pointers instead of 20, and no Stub to
go through to reach the elements.  The same mechanism stores PAIR! values.

**Array.**  Anything else is a frozen array, like a BLOCK!'s.

### Telling Them Apart

Nothing in the Cell's heart says which form it is.  The code works it out
from the payload, mostly using bits that the garbage collector and the
[Cells and Stubs](/docs/implementation/cells-and-stubs/) design already
provide:

1. **Bytes:** the Cell says payload 1 isn't a pointer for the GC to mark.
2. **Pairing:** payload 1 points to something whose first byte has
   `BASE_FLAG_CELL` set, so it's a Cell, the first of the pair.
3. **Wordlike:** payload 1 points to a Stub of flavor SYMBOL.
4. **List with a blank:** a Stub of flavor SOURCE whose mirror byte is set.
5. **Array:** a SOURCE Stub without one.

`Sequence_Len()` and `Copy_Sequence_At()` each go through these in order.
Neither builds an array to answer.

## SingleHeart

The most common question about a sequence isn't "what is element N" but
"is this `foo:`" or "is this `:(...)`": one element of some type plus a
blank at one end.  Every encoding but the byte form can answer that from
the Cell and what it points to, without copying any element out.
`Try_Get_Sequence_Singleheart()` does so, and returns a value of an enum
called `SingleHeart`, which combines the heart of the non-blank element
with which end the blank is at:

```c
INLINE bool Is_Set_Word_Cell(const Cell* c) {
    return (
        Heart_Of(c) == HEART_CHAIN and
        TRAILING_BLANK_AND(WORD) == Try_Get_Sequence_Singleheart(c)
    );
}
```

The two facts are one value on purpose.  When they were separate, it was
easy to test "has a leading blank" without first checking that the
sequence had exactly one other element, and static analysis kept finding
bugs of that kind.  The enum's values are deliberately outside the range of
a heart byte, so it also can't be compared with a heart by mistake, and it
works in a `switch`.

## Binding

Revolt lets a list carry a binding at its *tip*, separate from the bindings
of the elements inside it.  Sequences follow the same model: `a.b` can be
bound as a whole, and its `a` can have its own binding.  (The
[Binding](/docs/concepts/binding/) page covers why.)

The wordlike form has a wrinkle.  The Cell for `foo:` is a WORD! Cell, so it
has one binding slot, shared by the sequence and the word inside it.  Today,
taking the word out of a bound `foo:` gives a bound `foo`:

<!-- doctest: positive-test -->
```
foo: 1020
chain: $foo:
assert [1020 = get chain.1]
```

That's different from what you'd get with a two-element array, where the
tip binding and the element's binding are separate.  The wordlike Cell's
second payload slot is unused, so it could hold the element's own binding
when it has one, making the two forms behave alike.  That's an open design
question.

## What It Saves

At the time the pairing form was added, a plain boot of the interpreter
made 1,648 two-element sequences that weren't wordlike.  Pairings save 8
platform pointers on each: about 100 KB on a 64-bit build.  The wordlike
form saves far more, since it applies to every `foo:` and `/foo` in loaded
code, and each one would otherwise cost 20 pointers instead of 4.

The savings aren't only in bytes.  A WORD!-like sequence has the same
locality as a WORD!: to reach the symbol, you go through one pointer, not
through a Stub to an allocation to a Cell to the symbol.

## Where to Read More

| File | What's there |
|---|---|
| `%cell-sequence.h` | Making sequences (`Pop_Sequence()`, `Init_Any_Sequence_Pairlike()`, the byte form), the element rules in `Check_Sequence_Element()`, and reading them back with `Sequence_Len()`, `Copy_Sequence_At()` and `Try_Get_Sequence_Singleheart()`. |
| `%enum-types.h` | `SingleHeart` and its helpers.  The enum's values are generated into `%tmp-hearts.h`. |
| `%stub-source.h` | The mirror byte. |
| `%struct-cell.h` | `CELL_FLAG_LEADING_BLANK`. |

The repository's `tests/scanner/sequence.scan.test.r` checks how many
variations of sequence syntax scan, by turning each sequence into
nested lists and comparing with what was expected.
