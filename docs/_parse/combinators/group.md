---
title: GROUP!
parent: Running Code
grand_parent: Combinators
nav_order: 1
---

# GROUP!

A GROUP! in a rule runs as ordinary code.  It doesn't match anything in
the input, and gives back what the code gives back:

```
>> parse [a] ['a (1 + 2)]
== 3

>> n: null
== \~null~\  ; antiform (logic!)

>> parse "aaa" [n: tally "a" (n * 10)]
== 30
```

Errors in a group are errors, not mismatches: the parse stops.

A group whose code gives back nothing (like `(print "hi")` or a
COMMENT) doesn't change the result of the rule block it's in.

## See Also

* [INLINE](/docs/dialects/parse/combinators/inline/), to run code that
  makes a rule
* [CONDITIONAL](/docs/dialects/parse/combinators/conditional/), to make a
  rule depend on code
