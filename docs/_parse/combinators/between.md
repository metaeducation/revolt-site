---
title: BETWEEN
parent: Positions and Seeking
grand_parent: Combinators
nav_order: 3
---

# BETWEEN

Takes two rules.  Matches the left one, then moves forward until the right
one matches, and gives back a copy of what was in between:

```
>> parse "<<hello>>" [between "<<" ">>"]
== "hello"

>> parse [a 1 2 3 b] [between 'a 'b]
== [1 2 3]
```

The right rule is matched too, so parsing goes on after it:

```
>> parse "(one)(two)" [collect [some keep between "(" ")"]]
== ["one" "two"]
```

## See Also

* [TO](/docs/dialects/parse/combinators/to/) and
  [THRU](/docs/dialects/parse/combinators/thru/)
* [ACROSS](/docs/dialects/parse/combinators/across/)
