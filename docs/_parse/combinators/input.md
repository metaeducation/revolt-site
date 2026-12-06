---
title: INPUT
parent: Positions and Seeking
grand_parent: Combinators
nav_order: 8
---

# `<input>`

Gives back the input that was passed to PARSE, at the position it started
from:

```
>> parse "abc" ["ab" accept <input>]
== "abc"
```

## `<subinput>`

Inside [SUBPARSE](/docs/dialects/parse/combinators/subparse/) or INTO,
`<subinput>` gives the series that's being parsed into, where `<input>`
still gives the outer input:

```
>> parse ["xyz"] [into ["x" accept <subinput>]]
== "xyz"

>> parse ["xyz"] [into ["x" accept <input>]]
== ["xyz"]
```

## See Also

* [`<here>`](/docs/dialects/parse/combinators/here/)
