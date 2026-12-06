---
title: BLOB!
parent: Values as Rules
grand_parent: Combinators
nav_order: 4
---

# BLOB!

A BLOB! rule matches its bytes:

```
>> parse #{AABBCC} [#{AA} #{BBCC}]
== #{BBCC}
```

On a list, it matches a BLOB! item.

## See Also

* [TEXT!](/docs/dialects/parse/combinators/text/)
