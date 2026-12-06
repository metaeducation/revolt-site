---
title: AHEAD
parent: Optional and Conditional
grand_parent: Combinators
nav_order: 6
---

# AHEAD

Runs a rule to check what comes next, but doesn't move through the input.
If the rule fails, AHEAD fails:

```
>> parse [1 2] [ahead integer! some integer!]
== 2

>> parse "abc" [ahead "a" "abc"]
== "abc"
```

AHEAD gives back the result of the rule it ran:

```
>> x: null
== \~null~\  ; antiform (logic!)

>> parse [1 2] [x: ahead integer!, some integer!]
== 2

>> x
== 1
```

## NOT AHEAD

`not ahead` succeeds only if the rule *doesn't* match, again without
moving:

```
>> parse ["a"] [not ahead integer!, text!]
== "a"
```

## See Also

* [NOT](/docs/dialects/parse/combinators/not/)
* [FURTHER](/docs/dialects/parse/combinators/further/)
