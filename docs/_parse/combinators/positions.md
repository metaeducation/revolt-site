---
title: Positions and Seeking
parent: Combinators
nav_order: 4
has_children: true
---

# Positions and Seeking

Rules that look for things further on, jump around, or report where parsing is.

| Combinator | What it does |
|---|---|
| [`to`](/docs/dialects/parse/combinators/to/) | Move up to where a rule matches |
| [`thru`](/docs/dialects/parse/combinators/thru/) | Move up to and through where a rule matches |
| [`between`](/docs/dialects/parse/combinators/between/) | Copy what's between two rules' matches |
| [`seek`](/docs/dialects/parse/combinators/seek/) | Jump to a position or index |
| [`<here>`](/docs/dialects/parse/combinators/here/) | Give back the current position |
| [`<end>`](/docs/dialects/parse/combinators/end/) | Match only at the end of the input |
| [`<index>`](/docs/dialects/parse/combinators/index/) | Give back the index of the current position |
| [`<input>` `<subinput>`](/docs/dialects/parse/combinators/input/) | Give back the input PARSE (or SUBPARSE) started with |
| [`measure`](/docs/dialects/parse/combinators/measure/) | Give back how far a rule moved |
