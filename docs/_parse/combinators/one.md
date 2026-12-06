---
title: ONE
parent: Matching Items
grand_parent: Combinators
nav_order: 1
---

# ONE

Matches any one item of the input, and gives it back.  On text, the item is
a character, which is a RUNE!:

```
>> parse [a 1] [one one]
== 1

>> parse "ab" [one one]
== #b
```

A lone `@` means the same thing:

```
>> parse [a b] [@ @]
== b
```

ONE fails at the end of the input.

## TWO through FIVE

TWO, THREE, FOUR and FIVE match that many items.  On text they give back
the text they matched.  On a list they give back the items as a
[SPLICE!](/docs/datatypes/splice/), so KEEP adds them as separate items:

```
>> parse "abcd" [two two]
== "cd"

>> parse [a b c d] [collect [keep two, keep two]]
== [a b c d]
```

## See Also

* [NEXT](/docs/dialects/parse/combinators/next/)
* [SKIP](/docs/dialects/parse/combinators/skip/)
