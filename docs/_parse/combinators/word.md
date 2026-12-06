---
title: WORD!
parent: Values as Rules
grand_parent: Combinators
nav_order: 10
---

# WORD!

A WORD! that isn't a keyword uses what its variable holds as a rule:

```
>> greeting: "hello"
== "hello"

>> parse "hello world" [greeting space "world"]
== "world"
```

A variable can hold a BLOCK!, GROUP!, TEXT!, BLOB!, RUNE!, datatype,
BITSET! or SPLICE!.  Anything else is an error: to match a value a
variable holds literally, pin it with `@` (see
[PINNED!](/docs/dialects/parse/combinators/pinned/)).

A TUPLE! like `obj.rule` works the same way.

## See Also

* [BLOCK!](/docs/dialects/parse/combinators/block/)
* [PINNED!](/docs/dialects/parse/combinators/pinned/)
