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

The interpreter is written in C, and also compiles as C++ with extra
static checking provided by [Needful](https://needful.metaeducation.com).
Notes here refer to source files by name, such as `%struct-cell.h`; they
are in `src/include/` of the [Revolt
repository](https://github.com/metaeducation/revolt).
