---
title: BITSET!
parent: Values as Rules
grand_parent: Combinators
nav_order: 8
---

# BITSET!

On text, a BITSET! matches one character in the set, and gives it back:

```
>> digit: charset "0123456789"
== &[bitset! #{000000000000FFC0}]

>> parse "2024" [some digit]
== #4
```

On a BLOB!, it matches one byte in the set, and gives back the byte as an
INTEGER!.

## See Also

* [RUNE!](/docs/dialects/parse/combinators/rune/)
