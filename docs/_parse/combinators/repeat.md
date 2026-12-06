---
title: REPEAT
parent: Looping
grand_parent: Combinators
nav_order: 5
---

# REPEAT

Takes a count and a rule, and runs the rule that many times.  It gives
back the result of the last match:

```
>> parse "aaa" [repeat 3 "a"]
== "a"

>> parse "aaa" [repeat 2 "a" "a"]
== "a"
```

The count is a rule too, so it can come from a GROUP!:

```
>> n: 2
== 2

>> parse "aa" [repeat (n) "a"]
== "a"
```

## Ranges

A block of two integers gives a minimum and a maximum.  REPEAT matches as
many as it can up to the maximum, and fails if it can't reach the minimum:

```
>> parse "aaa" [repeat ([1 3]) "a"]
== "a"

>> parse "aaaa" [repeat ([1 3]) "a" "a"]
== "a"
```

A `_` for the minimum means zero.  A `#` for the maximum means no limit,
and `#` on its own means "zero or more", the same as `try some`:

```
>> parse "aa" [repeat ([_ 3]) "a"]
== "a"

>> parse "aaaaa" [repeat ([2 #]) "a"]
== "a"

>> parse "aaa" [repeat (#) "a"]
== "a"
```

Plain integers like `10` aren't repeat counts on their own: as a rule, an
INTEGER! just gives back that integer.

## See Also

* [SOME](/docs/dialects/parse/combinators/some/)
* [TALLY](/docs/dialects/parse/combinators/tally/)
* [BREAK](/docs/dialects/parse/combinators/break/) and
  [STOP](/docs/dialects/parse/combinators/stop/)
