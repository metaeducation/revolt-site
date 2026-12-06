---
title: VETO
parent: Optional and Conditional
grand_parent: Combinators
nav_order: 4
---

# VETO

Stops the current alternative, and moves on to the next `|`:

```
>> parse [a 1] [word! veto | word! integer!]
== 1
```

When ordinary code should decide whether an alternative goes on, use
[CONDITIONAL](/docs/dialects/parse/combinators/conditional/) with a GROUP!
instead:

```
>> parse [1 2 3] [cond (1 > 2) some integer! | to <end> (<other>)]
== <other>
```

## See Also

* [CONDITIONAL](/docs/dialects/parse/combinators/conditional/)
* [Sequencing](/docs/dialects/parse/concepts/sequencing/)
