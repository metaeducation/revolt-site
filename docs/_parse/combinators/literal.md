---
title: LITERAL
parent: Matching Items
grand_parent: Combinators
nav_order: 4
---

# LITERAL

Matches the next value in the rule block literally.  `lit` is the short
name:

```
>> parse [some] [literal some]
== some

>> parse [123] [lit 123]
== 123
```

Without LITERAL, `some` would be the SOME keyword and `123` would be an
INTEGER! rule (which gives back 123 without matching anything).

A quote mark does the same thing (`'some`, `'123`).  LITERAL is clearer
when the value being matched is itself quoted: `lit ''x` instead of
`'''x`.

## See Also

* [QUOTED!](/docs/dialects/parse/combinators/quoted/)
* [PINNED!](/docs/dialects/parse/combinators/pinned/), for matching what
  a variable holds
