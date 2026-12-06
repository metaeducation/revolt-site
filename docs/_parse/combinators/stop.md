---
title: STOP
parent: Looping
grand_parent: Combinators
nav_order: 7
---

# STOP

Breaks out of the innermost loop (SOME, WHILE, REPEAT, CYCLE and the
like), making that loop succeed.  STOP can take a rule; its result becomes
the loop's result:

```
>> parse [1 2 a] [some [integer! | stop word!]]
== a

>> parse "aaabbb" [cycle ["a" | "b" | stop (#done)]]
== #done
```

The loop ends at the position STOP left it at, so parsing carries on from
there:

```
>> parse [1 2 a] [some [integer! | stop (<x>)] word!]
== a
```

## See Also

* [BREAK](/docs/dialects/parse/combinators/break/), which makes the loop
  fail instead
* [ACCEPT](/docs/dialects/parse/combinators/accept/), which ends the whole
  parse
