---
title: TO
parent: Positions and Seeking
grand_parent: Combinators
nav_order: 1
---

# TO

Moves through the input up to where a rule would match, stopping *before*
the match:

```
>> parse "abcd" [to "c" across to <end>]
== "cd"
```

The result is what the rule gave when it matched:

```
>> x: null
== \~null~\  ; antiform (logic!)

>> parse [a 1 b] [x: to integer!, integer! word!]
== b

>> x
== 1
```

If the rule never matches, TO fails.  `to <end>` always succeeds, and is
the usual way to say "the rest of the input".

## See Also

* [THRU](/docs/dialects/parse/combinators/thru/), which stops after the
  match instead
* [BETWEEN](/docs/dialects/parse/combinators/between/)
