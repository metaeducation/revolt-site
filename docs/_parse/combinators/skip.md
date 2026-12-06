---
title: SKIP
parent: Matching Items
grand_parent: Combinators
nav_order: 3
---

# SKIP

Takes a count, and moves that many items through the input.  It gives back
the position it moved to:

```
>> parse [a b "Much more literate!"] [skip 2, text!]
== "Much more literate!"

>> parse "abcdef" [skip 4 across to <end>]
== "ef"
```

The count is a rule, so it can come from a GROUP!.  Skipping past the end
of the input fails.

In historical PARSE, SKIP matched one item.  That's
[ONE](/docs/dialects/parse/combinators/one/) now.

## See Also

* [ONE](/docs/dialects/parse/combinators/one/)
* [SEEK](/docs/dialects/parse/combinators/seek/)
