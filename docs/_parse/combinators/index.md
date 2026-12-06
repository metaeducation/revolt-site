---
title: INDEX
parent: Positions and Seeking
grand_parent: Combinators
nav_order: 7
---

# `<index>`

Gives back the index of the current position in the input, without moving:

```
>> parse "aa" ["a" accept <index>]
== 2

>> parse [a a] ['a 'a <index>]
== 3
```

## See Also

* [`<here>`](/docs/dialects/parse/combinators/here/)
* [MEASURE](/docs/dialects/parse/combinators/measure/), for the length of
  what a rule matches
