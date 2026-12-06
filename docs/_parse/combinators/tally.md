---
title: TALLY
parent: Looping
grand_parent: Combinators
nav_order: 4
---

# TALLY

Runs a rule as many times as it matches, and gives back how many times
that was.  Zero is fine, so TALLY never fails:

```
>> parse "aaa" [tally "a"]
== 3

>> parse "ababab" [tally "ab"]
== 3

>> n: null
== \~null~\  ; antiform (logic!)

>> parse "bbb" [n: tally "a", some "b"]
== "b"

>> n
== 0
```

## TALLY vs. MEASURE

TALLY counts matches.  [MEASURE](/docs/dialects/parse/combinators/measure/)
counts how much input a rule moved through:

```
>> parse "ababab" [measure some "ab"]
== 6
```

## See Also

* [SOME](/docs/dialects/parse/combinators/some/)
* [REPEAT](/docs/dialects/parse/combinators/repeat/)
