---
title: REMOVE
parent: Changing the Input
grand_parent: Combinators
nav_order: 2
---

# REMOVE

Removes whatever input a rule matches from the input series:

```
>> str: "a-b-c"
== "a-b-c"

>> parse str [some [remove "-" | one]]
== #c

>> str
== "abc"
```

## See Also

* [CHANGE](/docs/dialects/parse/combinators/change/)
* [INSERT](/docs/dialects/parse/combinators/insert/)
