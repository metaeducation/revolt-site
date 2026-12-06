---
title: ELIDE
parent: Invisible Rules
grand_parent: Combinators
nav_order: 1
---

# ELIDE

Runs a rule, but leaves the result of the rule block it's in alone:

```
>> parse "aaab" [some "a" elide "b"]
== "a"
```

The rule still has to match:

<!-- doctest: negative-test match="parse-mismatch" -->
```
parse "a" [elide "b"]
```

## See Also

* [COMMENT](/docs/dialects/parse/combinators/comment/)
* [Synthesis](/docs/dialects/parse/concepts/synthesis/)
