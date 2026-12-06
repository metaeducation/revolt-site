---
title: THRU
parent: Positions and Seeking
grand_parent: Combinators
nav_order: 2
---

# THRU

Moves through the input up to where a rule matches, and through that
match:

```
>> parse "abcd" [thru "c" across to <end>]
== "d"

>> parse "hello world" [thru space across to <end>]
== "world"
```

As with [TO](/docs/dialects/parse/combinators/to/), the result is what
the rule gave when it matched, and THRU fails if the rule never matches.

## See Also

* [TO](/docs/dialects/parse/combinators/to/)
* [BETWEEN](/docs/dialects/parse/combinators/between/)
