---
title: RUNE!
parent: Values as Rules
grand_parent: Combinators
nav_order: 3
---

# RUNE!

A RUNE! rule matches its characters.  It's case-sensitive:

```
>> parse "abc" [#a #b #c]
== #c

>> parse "abc" [#abc]
== #abc

>> parse "A" [try #a, #A]
== #A
```

On a list, it matches a RUNE! item.

## See Also

* [TEXT!](/docs/dialects/parse/combinators/text/)
* [BITSET!](/docs/dialects/parse/combinators/bitset/)
