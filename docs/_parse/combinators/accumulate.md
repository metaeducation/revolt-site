---
title: ACCUMULATE
parent: Building Results
grand_parent: Combinators
nav_order: 4
---

# ACCUMULATE

Runs a rule as many times as it matches, and gives back a block of the
results.  It's a shorter (and faster) way to write `collect [opt some keep
...]`:

```
>> parse [1 2 3] [accumulate integer!]
== [1 2 3]

>> parse "abc" [accumulate one]
== [#a #b #c]
```

Zero matches gives an empty block:

```
>> nums: null
== \~null~\  ; antiform (logic!)

>> parse [a b] [nums: accumulate integer!, some word!]
== b

>> nums
== []
```

## See Also

* [COLLECT](/docs/dialects/parse/combinators/collect/)
* [TALLY](/docs/dialects/parse/combinators/tally/), which counts the
  matches instead
