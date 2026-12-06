---
title: Calling Functions
parent: Running Code
grand_parent: Combinators
nav_order: 3
---

# Calling Functions

A path starting with `/`, like `/negate`, calls a function.  Its arguments
come from the rules that follow, one rule for each argument:

```
>> parse [1] [/negate integer!]
== -1
```

Calls can nest:

```
>> parse ["abc"] [/reverse /copy text!]
== "cba"
```

## See Also

* [GROUP!](/docs/dialects/parse/combinators/group/), for ordinary code
