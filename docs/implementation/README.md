# docs/implementation

Notes on how the interpreter is built, for people reading or working on
the C source.

This README is not part of the site.  See `docs/README.md` for how pages
and examples are written and tested.

## What Belongs Here

**A page goes in Implementation if it explains how the interpreter does
something, rather than what the language does.**  The language's behavior
belongs in Concepts, Datatypes and Natives, even when the reason for it is
an implementation detail.

Most code on these pages is C, in ```` ```c ```` or ```` ```text ````
fences, which are not tested.  Rebol examples, where a page has them, are
tested like everywhere else.

Since C source moves, describe a mechanism and its reasons rather than
reproducing large chunks of code, and name the source file where it lives
so a reader can go and look.
