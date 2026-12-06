---
title: Optional and Conditional
parent: Combinators
nav_order: 1
has_children: true
---

# Optional and Conditional

Rules that may match nothing, that check without moving, or that decide whether an alternative goes on.

| Combinator | What it does |
|---|---|
| [`try`](/docs/dialects/parse/combinators/try/) | If the rule fails, succeed with NULL without moving |
| [`optional` (`opt`)](/docs/dialects/parse/combinators/optional/) | If the rule fails, succeed with VOID! without moving |
| [`conditional` (`cond`)](/docs/dialects/parse/combinators/conditional/) | Fail if the rule gives back NULL |
| [`veto`](/docs/dialects/parse/combinators/veto/) | Stop this alternative and go on to the next `|` |
| [`not`](/docs/dialects/parse/combinators/not/) | Run a rule in the negated sense |
| [`ahead`](/docs/dialects/parse/combinators/ahead/) | Check that a rule matches here, without moving |
| [`further`](/docs/dialects/parse/combinators/further/) | Fail if the rule matched without moving |
