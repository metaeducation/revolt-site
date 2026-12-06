---
title: Running Code
parent: Combinators
nav_order: 8
has_children: true
---

# Running Code

Rules that run ordinary code, or build rules with it.

| Combinator | What it does |
|---|---|
| [`(...)`](/docs/dialects/parse/combinators/group/) | Run code; give back its result |
| [`inline`](/docs/dialects/parse/combinators/inline/) | Use what code gives back as a rule |
| [`/name`](/docs/dialects/parse/combinators/action/) | Call a function with rule results as its arguments |
| [`panic`](/docs/dialects/parse/combinators/panic/) | Stop with an error about the input |
