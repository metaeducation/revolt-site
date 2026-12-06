---
title: Datatypes as Rules
parent: Values as Rules
grand_parent: Combinators
nav_order: 7
---

# Datatypes as Rules

On a list, a datatype matches one item of that type, and gives it back:

```
>> parse [a 10] [word! integer!]
== 10
```

On text, a datatype *transcodes* the next value from the input, and gives
back the value:

```
>> parse "123" [integer!]
== 123

>> t: null
== \~null~\  ; antiform (logic!)

>> parse "***-[A String]- 1020" [some "*", t: text!, integer!]
== 1020

>> t
== "A String"
```

On a list, `not integer!` matches one item that isn't an INTEGER!.

## See Also

* [MATCH](/docs/dialects/parse/combinators/match/), for type checks like
  `even?`
