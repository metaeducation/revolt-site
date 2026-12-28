---
layout: default
title: Implementation
nav_order: 8
has_children: true
permalink: /docs/implementation/
---

# Implementation

Notes on how the interpreter is built.  The rest of the site is about the
language; these pages are about the C underneath it, for people who want
to read or work on the source, or borrow its techniques.

| Page | What it covers |
|---|---|
| [Cells and Stubs](/docs/implementation/cells-and-stubs/) | The two fixed-size building blocks of all data, how one header byte tells them apart from each other and from UTF-8 text, and how the C++ build checks antiform rules at compile time for free. |
| [Flexes](/docs/implementation/flexes/) | The resizable Stubs behind every series: where their memory comes from, how they grow and shrink, and what is kept past the end of their content. |
| [UTF-8 Everywhere](/docs/implementation/utf8-everywhere/) | Why all text is stored as UTF-8, how indexing by character stays cheap with a single cached position per string, how a BLOB! can share a string's bytes safely, and how other languages compare. |
| [Sequences](/docs/implementation/sequences/) | How PATH!, CHAIN! and TUPLE! replace historical Rebol's REFINEMENT!, SET-WORD! and the rest, and the five ways a sequence is stored so that `foo:` costs no more than `foo`. |
| [The Lifting Ladder](/docs/implementation/lifting-ladder/) | How one byte per Cell records quoting, quasiforms, antiforms and "bedrock" so that asking a value's kind (or whether it is null) is a single read, and how variables, TWEAK and Duals handle states that no value can represent. |
| [Constness](/docs/implementation/constness/) | How one header bit makes a reference read-only and spreads through running code, how it relates to PROTECT, FREEZE and the holds on running series, and how C `const` (checked by the C++ build) keeps natives from skipping the check. |

The interpreter is written in C, and also compiles as C++ with extra
static checking provided by [Needful](https://needful.metaeducation.com).
Notes here refer to source files by name, such as `%struct-cell.h`; they
are in `src/include/` of the [Revolt
repository](https://github.com/metaeducation/revolt).
