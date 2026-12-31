---
layout: default
title: Papers
nav_order: 9
permalink: /papers/
---

# Papers

Longer pieces, written as papers rather than reference pages.  Each one
takes a single problem that comes up in many languages, states it
independently of Rebol, and then shows Revolt's answer and how it fits
with the rest of the design.  The documentation pages say *what* Revolt
does; these say *why* it should work that way, for readers who know
other languages.

## Foundational paper

| Paper | What it covers |
|---|---|
| [Quotation Below Zero: Isotopes and the Lifting Ladder](/assets/papers/isotopes.pdf) (PDF, draft) | **Start here.**  The model the rest of Revolt rests on.  Programs that handle other programs need to hold whatever a computation produced, including signals such as "nothing found", "this failed" and "splice these".  The paper extends quotation one level below zero: signals are *antiforms* of existing types, which can't be stored in lists, and LIFT, the generalization of QUOTE, turns any of them into ordinary data and back.  Covers the infinite-distinction lemma, the lifting ladder and its laws, the three storage classes, how a gap in LIFT's image makes room for errors as values, and comparisons with Option types, sentinels, Raku, Wolfram, Template Haskell and multiple values. |

## Companion papers

Each of these builds on *Quotation Below Zero* to address a specific
language-design problem made tractable by the isotope model.  They share
a theme: something other languages must build into their specification
or compiler becomes ordinary library code.  ECMAScript hardcodes which
statements may vanish; in Revolt any function can declare it.  Exception
boundaries become a rule about where a failure is delivered.  Two loops
can be composed into one by a function a user could write.

| Paper | What it covers |
|---|---|
| [Ghost Busting: Safe Vanishing Through Value Isotopes](/assets/papers/ghost-busting.pdf) (PDF, draft) | How expressions such as comments, assertions and logging can leave no trace in a sequence without an earlier value silently resurfacing when a step returns nothing.  Covers light and heavy voids, why permission to vanish belongs to the step producer rather than the value, the discarded-result rule, comparisons with ECMAScript `UpdateEmpty` and Perl/Lua, and how usermode PARSE applies the same discipline. |
| [Whose Error Is It? Definitional Failure in a Dynamic Language](/assets/papers/definitional-failure.pdf) (PDF, draft) | Separates failures declared as part of a function's contract from unrelated errors escaping its implementation, using a settings reader whose caller's TRY cannot mistake a missing prerequisite for a missing settings file.  Shows how moving `TRY` across a meta assignment separates *preservation*, *acknowledgment*, and *propagation* without a mutable "handled" flag, while keeping a local check against silently ignoring delivered failures.  Compares Swift, Zig, Go and Midori's error model. |
| [Much Ado About Nothing: The Zero Cases of Composable Values](/assets/papers/zero-cases.pdf) (PDF, draft) | Derives the zero-cardinality states of composable values by holding consumers fixed: empty splice (`none`), empty pack (heavy void), singleton pack of null (heavy null), and light void.  Covers a partition law for value-returning `all` and `any`, composing two sequential loops into one (`for-both`), and where cardinality stops explaining absence. |

Every example in a paper was run against the interpreter when the paper
was last revised.  Where a paper and the documentation disagree, the
documentation's tested examples are the better guide.

## Building

The papers are written in HTML with a print stylesheet, in `papers/` at
the top of the site repository, and printed to PDF with Edge or Chrome:

```text
python tools/build-papers.py
```

The PDFs in `docs/assets/papers/` are committed, so building the site
doesn't need a browser.
