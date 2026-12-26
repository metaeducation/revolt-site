---
layout: default
title: UTF-8 Everywhere
parent: Implementation
nav_order: 3
permalink: /docs/implementation/utf8-everywhere/
---

# UTF-8 Everywhere

Revolt keeps all of its text as UTF-8: strings, words, file names, URLs,
and the RUNE!s that stand for single characters.  The bytes in memory are
the bytes that are read from files, sent over the network, scanned as
source code, and handed to C code through the API.  Nothing is converted
on the way in or out.

Historical Rebol did otherwise.  R3-Alpha stored each string as either
Latin-1 or UCS-2 (16 bits per character), and Red stores each one as
Latin-1, UCS-2 or UCS-4, widening the whole string when a wider character
is added.  Those designs make indexing by character O(1), because every
character in a given string is the same size.  But they convert text at
every boundary, they can need several bytes for every character because of
one wide one, and in R3-Alpha's case, characters outside the 16-bit range
couldn't be stored at all.

The name comes from the [UTF-8 Everywhere](https://utf8everywhere.org/)
manifesto, which argues for using UTF-8 inside programs as well as between
them.  The cost of doing that in Rebol is that series are indexed by
character: `skip`, `pick`, `at` and `index of` all count codepoints, and in
UTF-8 a codepoint is anywhere from 1 to 4 bytes.  Most of this page is about
how Revolt makes that cheap enough.

## What a String Guarantees

A string's data lives in a [Strand](/docs/implementation/flexes/), the
byte [Flex](/docs/implementation/flexes/) subclass for UTF-8.  A Strand
always holds:

* **Valid UTF-8.**  No overlong encodings, no surrogates (U+D800 to
  U+DFFF), and nothing above U+10FFFF.

* **No zero bytes.**  So a `'\0'` can always mark the end, and the data can
  be given to C as a `char*` without copying.

* **A `'\0'` after the content.**  (The Flexes page explains how every
  byte Flex keeps room for it.)

* **Its codepoint count**, cached in the Stub's MISC slot, so `length of`
  is O(1).  The byte count is the Flex's ordinary used length.  Symbols,
  the spellings of words, don't cache a count: they need the slot for other
  things, and are usually short enough to count.

These are checked once, when bytes become text: when source is scanned,
when a BLOB! is converted with TO or AS, and when text comes in through
the API.  Some of those paths also refuse carriage returns, or convert
CR LF to LF, according to a mode the caller picks.  After that, code that
walks a string trusts it, and decodes without checking anything.

### The All-ASCII Shortcut

When a Strand's byte count equals its codepoint count, every character is
one byte, so a codepoint index *is* a byte offset.  Every lookup tests that
first, and in all-ASCII text (which includes most source code) indexing
costs the same as in a byte array.  Symbols, which have no count, keep a
flag saying whether they're all ASCII instead.

## The Bookmark

For a string with wider characters, a lookup has to scan.  It can start
from the head (index 0, offset 0) or from the tail (the codepoint count and
the byte count), so finding a character never takes more than half the
string.  But iterating with an index would then cost O(n) per step, and
O(n²) for a whole string.

So each Strand can also have one **bookmark**: a remembered pair of a
codepoint index and the byte offset where that codepoint starts.  A lookup
starts from whichever of the head, the tail, or the bookmark is nearest,
counting the distance in codepoints.  Then it makes the position it found
the new bookmark.  The next lookup, usually for a nearby position, starts
right there.

![A 14-codepoint, 23-byte string, drawn as a row of bytes grouped into characters of 1 to 4 bytes, with each character's index above and its byte offset below.  Three starting points are marked: the head at index 0, the bookmark at index 7 (byte 10), and the tail at index 14 (byte 23).  Looking up index 9 scans forward two codepoints from the bookmark.  Below, the Strand's fields: 23 bytes used, 14 codepoints in MISC, and LINK pointing to the bookmark.](/assets/images/implementation/utf8-bookmark.svg)

Some details:

* **The bookmark is kept outside the Stub.**  It's a one-element Flex
  hanging off the Strand's LINK slot, allocated the first time it's needed
  and freed along with the Strand.  The garbage collector doesn't see it.

* **Short strings don't get one.**  A string shorter than
  `MIN_STRAND_LEN_FOR_BOOKMARK` codepoints (the size of a Cell: 32 on 64-bit
  builds) is scanned directly.  Symbols never get one either.

* **Positions near either end aren't recorded.**  A position within
  `MIN_STRAND_LEN_FOR_BOOKMARK` codepoints of the head or tail is cheap to
  find again, so the bookmark stays wherever it was last useful.

* **The reverse lookup uses it too.**  Turning a byte offset back into a
  codepoint index, which happens when a string is edited through a BLOB!
  (below), works the same way, measuring distance in bytes.

### One Rule for Edits

A bookmark is only a cache, so the danger is that an edit leaves it
pointing at the wrong byte.  Every edit to a Strand's content (insert,
change, remove, clear, and setting a single character) finishes with the
same call, `Update_Strand_Bookmark_After_Edit_At()`, given the index and
byte offset where the edit happened:

* **A bookmark before the edit point is left alone.**  Nothing before it
  moved.  The same holds for a bookmark exactly at the edit point, because
  whatever codepoint is there now still starts at the same byte.

* **A bookmark after the edit point is moved back to it.**  Rather than
  working out how far the edit shifted it, the bookmark takes the position
  the edit already knows, which is also a good guess for where the next
  lookup will be.

* **If the string is now too short for a bookmark, it's freed.**

Checked builds verify the bookmark against a rescan of the string on a
fraction of edits and lookups (every time, with `DEBUG_VERIFY_STR_AT` or
`DEBUG_BOOKMARKS_ON_MODIFY`).  The stress scripts in the repository's
`tests/stress/` folder make thousands of scattered edits and lookups for
this check to watch.

### What It Doesn't Do

One bookmark serves code that walks a string, or works in one area of it.
Code that jumps around a long string with many wide characters still pays
for a scan on each jump, up to half the string.  That hasn't been a
bottleneck in practice.  Some of the designs compared below would fix it,
at the cost of more memory and more work on each edit.

## Decoding

A walk through a string moves one codepoint at a time.  Forward,
`Skip_Codepoint()` reads the lead byte, which says how many continuation
bytes follow, and jumps past all of them.  `Utf8_Next()` does the same
while decoding the codepoint.  Backward, `Step_Back_Codepoint()` steps over
continuation bytes (the ones that start with the bits `10`) to the lead
byte before them.

None of these reads a byte that isn't part of the character, so they don't
depend on the terminator, and would work on UTF-8 that isn't terminated.
Earlier versions found the end of a character by reading until a byte
wasn't a continuation byte, which reads one byte too far.  Measured on
ASCII, CJK, emoji and mixed text, taking the length from the lead byte cost
about the same overall.  It's faster on ASCII and on text that mixes
widths, and a little slower on long runs of 3- and 4-byte characters, where
the old loop's branches were easy for the CPU to predict.

### RUNE!

A RUNE! holding a short codepoint sequence, such as a single character,
keeps its UTF-8 in the Cell itself, with no Strand at all.  It's decoded by
the same routines.

## BLOB! Views of Strings

`as blob!` on a string gives a BLOB! that shares the string's bytes, and
`as text!` on a BLOB! gives a string that shares its bytes.  Neither
copies.  So `as text! read %big-file.txt` costs no more memory than the
file's bytes.

`as text!` checks that the bytes are valid UTF-8 and count the
codepoints.  It then turns the BLOB!'s `Binary` into a `Strand` in place,
by changing the Stub's flavor.  From then on, the BLOB! and the string are
two views of one Strand: the BLOB! counts in bytes, the string counts in
codepoints.

![A TEXT! cell at index 0 and a BLOB! cell at index 3 both point to one Strand holding the bytes 61, C3 A9, 62 and 63 (the text a, e-acute, b, c), followed by a zero terminator.  The byte offsets 0, 1, 3, 4 and 5 are marked as codepoint boundaries; offset 2, inside the two bytes of the e-acute, is not.](/assets/images/implementation/utf8-blob-alias.svg)

Editing through the BLOB! is allowed, as long as the string's guarantees
still hold afterward:

* **Inserting, changing and removing bytes** go through the same code as
  editing the string.  The position has to be a codepoint boundary, the
  bytes inserted have to be valid UTF-8 with no zero bytes, and the
  codepoint count and bookmark are updated just as if the edit had come
  through the TEXT!.

* **Reordering bytes** (REVERSE, SORT, SHUFFLE, SWAP) is only allowed when
  every byte involved is ASCII.  Moving single-byte characters around can't
  break UTF-8, and doesn't change the count or any byte offset.

* **ADD-TO-BINARY**, which can produce any byte by carrying, is refused.

<!-- doctest: positive-test -->
```
s: copy -[aébc]-
b: as blob! s
assert [b = #{61C3A96263}]

remove skip b 3  ; byte 3 starts the "b", a codepoint boundary
assert [s = -[aéc]-, 3 = length of s]
```

<!-- doctest: negative-test match="bad-utf8-bin-edit" -->
```
take skip (as blob! copy -[aébc]-) 2  ; byte 2 is inside the "é"
```

Turning a Binary into a Strand adds rules for everyone holding the BLOB!.
So `as text!` refuses a BLOB! that's marked CONST, since a read-only view
shouldn't be able to put limits on other code's mutable one.  (A frozen
BLOB! can't be edited by anyone, so it's allowed.)  It's also why every
byte Flex, not only Strands, keeps room for a terminator: any Binary might
become a Strand later.

## `Utf8(*)` in the Source

In the C source, unvalidated bytes are `Byte*` (or `char*` at the API), and
a pointer into data already known to be valid UTF-8 is a `Utf8(*)`, or
`Utf8(const*)` for read-only access.  In an ordinary build these are just
`Byte*` and `const Byte*`.

Built as C++ with `DEBUG_UTF8_EVERYWHERE`, they become small pointer
classes, in `%struct-char.h`, that don't allow `++`, `--` or `[n]`.  So code
that treats UTF-8 as one byte per character won't compile:

```c
Utf8(*) cp = Strand_Head(s);
Codepoint c = *cp++;     // won't compile: steps one byte, not one character

Codepoint c;
cp = Utf8_Next(&c, cp);  // decodes one codepoint and steps past it
```

Making a `Utf8(*)` from bytes takes an explicit conversion, which is a
claim that the bytes were validated.  Getting the raw bytes back for
copying takes `Utf8_As_Bytes()` or `Utf8_As_Chars()`.  This is how
R3-Alpha's string code, which indexed arrays of fixed-width characters
everywhere, was moved to UTF-8: switching the pointer types turned every
place that assumed one unit per character into a compile error.

## Other Designs

Other languages that store strings as UTF-8 have solved the indexing
problem in different ways.

| Design | Indexes by | How it finds a position |
|---|---|---|
| CPython (PEP 393), Red, R3-Alpha | codepoint | Not UTF-8: one fixed width per string, so indexing is O(1). |
| Go, Rust, Julia | byte offset | No lookup needed.  Rust and Julia raise an error for an offset inside a character. |
| Swift | opaque index | A table of positions at fixed strides, built the first time a large string needs UTF-16 offsets.  All-ASCII strings skip it. |
| PyPy | codepoint | A table of the byte position of every 4th codepoint, so any index is a short step from a table entry. |
| GNU Emacs buffers | character | Scans from the nearest of several known positions (buffer ends, the cursor, markers, the last lookup), and adds a marker after a long scan. |
| Revolt | codepoint | Scans from the nearest of the head, the tail, and one bookmark, which moves to each position found. |

**Byte-indexed languages** avoid the problem by not offering character
indexing.  Revolt can't, because Rebol series are indexed by character.
Its BLOB! views of strings do follow the same rule as Rust and Julia,
though: a byte position is only usable at a codepoint boundary.

**Swift** moved from UTF-16 to UTF-8 storage in Swift 5.  Its indexes
aren't integers, so its table, which it calls breadcrumbs, exists for
compatibility with UTF-16 APIs rather than for integer indexing.  As in
Revolt, all-ASCII strings take a shortcut.

**PyPy's** table gives O(1) indexing anywhere in a string, which a single
bookmark doesn't.  It can afford a table because Python strings never
change, so the table never needs updating.  A Revolt string can be edited
in place, and keeping a table correct would mean rebuilding everything
after the edit point.  The bookmark costs one fixed-size update per edit.

**Emacs** is the closest relative: it also converts character positions to
byte positions by scanning from the nearest known pair, and it also caches
the last lookup.  It has more known positions to start from, because a
buffer already tracks the cursor and markers.  It also notices when two
known positions are the same distance apart in characters and in bytes,
meaning everything between them is single-byte, and computes the answer
without scanning.  That's a generalization of Revolt's all-ASCII test,
which only compares the head with the tail.

## Where to Read More

| File | What's there |
|---|---|
| `%sys-utf8.h` | Validation and decoding: the lead-byte tables, `Back_Scan_Utf8_Char()` (checked) and `Back_Scan_Utf8_Char_Unchecked()`. |
| `%struct-char.h` | `Utf8(*)` and `Utf8(const*)`, and the classes they become under `DEBUG_UTF8_EVERYWHERE`. |
| `%stub-strand.h` | Strand access: length, size, `Skip_Codepoint()`, `Utf8_Next()`, the bookmark's edit rule and its checker. |
| `%t-string.c` | `Strand_At()` and `Strand_Index_At()`: the two lookups and the bookmark they share. |
| `%f-modify.c` | Insert, change and remove for strings and BLOB! views of them. |
| `%t-binary.c` | `Alias_Blob_As()` (`as text!` on a BLOB!) and the BLOB! operations that check for string views. |
