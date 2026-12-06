---
title: INLINE
parent: Running Code
grand_parent: Combinators
nav_order: 2
---

# INLINE

Runs a GROUP!, and uses what it gives back as a rule, as if that rule had
been written in its place:

```
>> parse "aaabbb" [inline ([some "a"]) inline ([some "b"])]
== "b"
```

If the code gives back nothing, INLINE does nothing:

```
>> parse "bbbaaa" [inline (if ok ["bbb"]) "aaa"]
== "aaa"

>> parse "aaa" [inline (if null ["bbb"]) "aaa"]
== "aaa"
```

## See Also

* [GROUP!](/docs/dialects/parse/combinators/group/)
* [WORD!](/docs/dialects/parse/combinators/word/), for rules held in
  variables
