---
title: JUST
parent: Building Results
grand_parent: Combinators
nav_order: 6
---

# JUST

Gives back the next value in the rule block as it is, without matching
anything in the input:

```
>> parse [] [just a]
== a

>> parse "abc" ["abc" just <done>]
== <done>
```

THE does the same, but keeps the value's binding, as THE does in ordinary
code.

## See Also

* [LITERAL](/docs/dialects/parse/combinators/literal/), which matches the
  value instead
* [GROUP!](/docs/dialects/parse/combinators/group/), for values computed
  by code
