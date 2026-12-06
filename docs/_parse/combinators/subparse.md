---
title: SUBPARSE
parent: Nested Input
grand_parent: Combinators
nav_order: 1
---

# SUBPARSE

Takes two rules.  The first one's result is the series to parse into, and
the second is the rule to parse it with.  The second rule has to match all
of it.  SUBPARSE gives back that rule's result:

```
>> parse [a [1 2 3] b] ['a subparse block! [some integer!] 'b]
== b

>> parse [a "xyz"] ['a subparse text! [some one]]
== #z
```

The series can come from anywhere, such as from a GROUP!:

```
>> parse [] [subparse ([1 2]) [some integer!]]
== 2
```

## INTO

INTO is SUBPARSE that parses into the next item of the input:

```
>> parse [[1 2] [3 4]] [some into [some integer!]]
== 4
```

## See Also

* [Sequencing](/docs/dialects/parse/concepts/sequencing/)
