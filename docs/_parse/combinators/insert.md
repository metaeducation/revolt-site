---
title: INSERT
parent: Changing the Input
grand_parent: Combinators
nav_order: 3
---

# INSERT

Inserts a value into the input series at the current position, and moves
past what was inserted.  The value comes from a rule, usually a GROUP!:

```
>> str: "ac"
== "ac"

>> parse str [one insert ("b") one]
== #c

>> str
== "abc"
```

## See Also

* [CHANGE](/docs/dialects/parse/combinators/change/)
* [REMOVE](/docs/dialects/parse/combinators/remove/)
