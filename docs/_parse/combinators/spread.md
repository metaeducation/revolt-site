---
title: SPREAD
parent: Building Results
grand_parent: Combinators
nav_order: 7
---

# SPREAD

Runs a rule that gives back a list, and gives back the list's items as a
[SPLICE!](/docs/datatypes/splice/).  KEEP adds a splice's items one by one,
rather than adding the list as one item:

```
>> parse [1 2 3] [collect [keep across some integer!]]
== [[1 2 3]]

>> parse [1 2 3] [collect [keep spread across some integer!]]
== [1 2 3]
```

## See Also

* [COLLECT](/docs/dialects/parse/combinators/collect/)
