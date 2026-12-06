---
title: NEXT
parent: Matching Items
grand_parent: Combinators
nav_order: 2
---

# NEXT

Moves one item forward in the input, and gives back the new position
rather than the item:

```
>> pos: null
== \~null~\  ; antiform (logic!)

>> parse [a b c] [next next pos: <here>, one]
== c

>> pos
== [c]
```

NEXT fails at the end of the input.

## See Also

* [ONE](/docs/dialects/parse/combinators/one/), which gives back the item
* [SKIP](/docs/dialects/parse/combinators/skip/)
