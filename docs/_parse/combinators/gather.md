---
title: GATHER
parent: Building Results
grand_parent: Combinators
nav_order: 5
---

# GATHER

Runs a rule, and gives back an object with a field for each EMIT that ran
in it.  EMIT takes a field name and a rule, and gives back the rule's
result as well as emitting it:

```
>> obj: parse [1 "hi"] [gather [emit x: integer!, emit y: text!]]
== &[object! [
    x: 1
    y: "hi"
]]
```

As with [COLLECT](/docs/dialects/parse/combinators/collect/), fields
emitted by a rule that then fails are dropped:

```
>> parse [1 "hi"] [gather [emit x: integer! word! | emit y: integer! text!]]
== &[object! [
    y: 1
]]
```

## See Also

* [COLLECT](/docs/dialects/parse/combinators/collect/), which builds a
  block instead
