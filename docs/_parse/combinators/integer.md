---
title: INTEGER!
parent: Values as Rules
grand_parent: Combinators
nav_order: 9
---

# INTEGER!

An INTEGER! rule doesn't match anything.  It gives back the integer:

```
>> parse "a" ["a" 10]
== 10
```

In historical PARSE, `3 rule` meant "match the rule 3 times".  That's
`repeat 3 rule` now.  With integers just giving back themselves, a count
can come from any rule:

```
>> parse "aaa" [repeat 3 "a"]
== "a"
```

## See Also

* [REPEAT](/docs/dialects/parse/combinators/repeat/)
