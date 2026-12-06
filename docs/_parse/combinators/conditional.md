---
title: CONDITIONAL
parent: Optional and Conditional
grand_parent: Combinators
nav_order: 3
---

# CONDITIONAL

Runs a rule, and fails if the rule's result is NULL.  `cond` is the short
name.  It's usually used with a GROUP!, to make a rule depend on a
condition in ordinary code:

```
>> verbose: null
== \~null~\  ; antiform (logic!)

>> parse [1 2] [cond (verbose) "never reached" | some integer!]
== 2

>> verbose: okay
== \~okay~\  ; antiform (logic!)

>> parse [a 1] [cond (verbose) word! integer!]
== 1
```

Any result that isn't NULL passes through:

```
>> x: null
== \~null~\  ; antiform (logic!)

>> parse [1] [x: cond (10 + 20) integer!]
== 1

>> x
== 30
```

## See Also

* [VETO](/docs/dialects/parse/combinators/veto/)
