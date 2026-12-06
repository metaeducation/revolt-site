---
title: COMMENT
parent: Invisible Rules
grand_parent: Combinators
nav_order: 2
---

# COMMENT

Skips the block, text, tag or rune after it.  It matches nothing, and
doesn't change the result:

```
>> parse "ab" ["a" comment [some "x" ("unused")] "b"]
== "b"
```

## See Also

* [ELIDE](/docs/dialects/parse/combinators/elide/)
