---
title: Looping
parent: Combinators
nav_order: 2
has_children: true
---

# Looping

Rules that run another rule many times, and the rules that end loops early.

| Combinator | What it does |
|---|---|
| [`some`](/docs/dialects/parse/combinators/some/) | One or more matches; gives back the last result |
| [`while` `until`](/docs/dialects/parse/combinators/while/) | Loop on a condition rule and a body rule |
| [`cycle`](/docs/dialects/parse/combinators/cycle/) | Loop until STOP or BREAK |
| [`tally`](/docs/dialects/parse/combinators/tally/) | Count how many times a rule matches (can be 0) |
| [`repeat`](/docs/dialects/parse/combinators/repeat/) | Match a rule a number of times, or a range of times |
| [`break`](/docs/dialects/parse/combinators/break/) | End the innermost loop, failing it |
| [`stop`](/docs/dialects/parse/combinators/stop/) | End the innermost loop, succeeding |
| [`accept`](/docs/dialects/parse/combinators/accept/) | End the whole PARSE now, with a result |
