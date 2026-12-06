---
title: CYCLE
parent: Looping
grand_parent: Combinators
nav_order: 3
---

# CYCLE

Runs a rule over and over, whether it matches or not, until a
[STOP](/docs/dialects/parse/combinators/stop/) or
[BREAK](/docs/dialects/parse/combinators/break/) ends the loop:

```
>> parse "aaabbb" [cycle ["a" | "b" | stop (#done)]]
== #done
```

CYCLE gives back what STOP gives back.  A rule that fails doesn't end the
loop, so a CYCLE with no STOP or BREAK that can be reached never ends.

## See Also

* [SOME](/docs/dialects/parse/combinators/some/)
* [WHILE](/docs/dialects/parse/combinators/while/)
