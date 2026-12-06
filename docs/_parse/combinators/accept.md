---
title: ACCEPT
parent: Looping
grand_parent: Combinators
nav_order: 8
---

# ACCEPT

Ends the whole PARSE right away, successfully, with the result of a rule.
The rest of the input doesn't have to match:

```
>> parse [1 2 a b] [some integer!, accept word!]
== a

>> parse [1 2 a b] [some integer!, accept (<ok>)]
== <ok>
```

The rule given to ACCEPT has to match.  If it doesn't, ACCEPT fails like
any other rule, so `accept integer! | ...` goes on to the next
alternative.

Historical PARSE called this RETURN.  ACCEPT is a different word so it
isn't mixed up with the RETURN of a function the PARSE is in.

## See Also

* [STOP](/docs/dialects/parse/combinators/stop/), which ends just one
  loop
