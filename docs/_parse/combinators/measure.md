---
title: MEASURE
parent: Positions and Seeking
grand_parent: Combinators
nav_order: 9
---

# MEASURE

Runs a rule, and gives back how far it moved through the input, in items
of the series (characters for text, values for a block):

```
>> parse "ababab" [measure some "ab"]
== 6

>> len: null
== \~null~\  ; antiform (logic!)

>> parse [a b c 1] [len: measure some word!, integer!]
== 1

>> len
== 3
```

This replaces the historical pattern of saving positions before and after
a rule and subtracting their indexes.

## See Also

* [TALLY](/docs/dialects/parse/combinators/tally/), which counts matches
  instead
