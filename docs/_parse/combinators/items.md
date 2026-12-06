---
title: Matching Items
parent: Combinators
nav_order: 3
has_children: true
---

# Matching Items

Rules that match items of the input without saying exactly what they are.

| Combinator | What it does |
|---|---|
| [`one` (`@`), `two` ... `five`](/docs/dialects/parse/combinators/one/) | Match any one item (or N items) |
| [`next`](/docs/dialects/parse/combinators/next/) | Move one item forward; give back the position |
| [`skip`](/docs/dialects/parse/combinators/skip/) | Move a number of items forward |
| [`literal` (`lit`)](/docs/dialects/parse/combinators/literal/) | Match the next value in the rules literally |
| [`match`](/docs/dialects/parse/combinators/match/) | Match an item against a type spec like `[tag! even?]` |
| [`any`](/docs/dialects/parse/combinators/any/) | Treat a block's items as alternatives |
