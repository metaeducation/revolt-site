---
title: Building Results
parent: Combinators
nav_order: 5
has_children: true
---

# Building Results

Rules that save, copy, collect and assemble values from what was matched.

| Combinator | What it does |
|---|---|
| [`word:`](/docs/dialects/parse/combinators/set-word/) | Save a rule's result in a variable |
| [`across`](/docs/dialects/parse/combinators/across/) | Copy the input a rule moved across |
| [`collect` `keep`](/docs/dialects/parse/combinators/collect/) | Collect a block of kept values |
| [`accumulate`](/docs/dialects/parse/combinators/accumulate/) | Block of every result of a repeated rule |
| [`gather` `emit`](/docs/dialects/parse/combinators/gather/) | Build an object from emitted fields |
| [`just` `the`](/docs/dialects/parse/combinators/just/) | Give back a value from the rules, matching nothing |
| [`spread`](/docs/dialects/parse/combinators/spread/) | Turn a list result into a SPLICE! |
