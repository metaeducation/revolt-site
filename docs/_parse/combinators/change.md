---
title: CHANGE
parent: Changing the Input
grand_parent: Combinators
nav_order: 1
---

# CHANGE

Takes two rules.  The first says what input to replace; the second gives
the value to put there.  The input series itself is changed:

```
>> str: "aXc"
== "aXc"

>> parse str [one change "X" ("b") one]
== #c

>> str
== "abc"
```

The replacement doesn't have to be the same size as what it replaces, and
parsing goes on after the new material:

```
>> data: [1 2 3]
== [1 2 3]

>> parse data [change integer! ([a b]) to <end>]
== \~()~\  ; antiform (void!)

>> data
== [[a b] 2 3]

>> parse data [one change integer! (spread [x y]) to <end>]
== \~()~\  ; antiform (void!)

>> data
== [[a b] x y 3]
```

## See Also

* [REMOVE](/docs/dialects/parse/combinators/remove/)
* [INSERT](/docs/dialects/parse/combinators/insert/)
