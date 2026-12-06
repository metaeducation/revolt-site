---
title: BREAK
parent: Looping
grand_parent: Combinators
nav_order: 6
---

# BREAK

Breaks out of the innermost loop (SOME, WHILE, REPEAT, TALLY and the
like), making that loop fail:

```
>> parse [1 2 a] [try some [integer! | word! break] to <end> (<broke>)]
== <broke>
```

Here SOME failed when it hit BREAK, so `try some` gave NULL and didn't
move.  `to <end>` then ran from the start.

## See Also

* [STOP](/docs/dialects/parse/combinators/stop/), which makes the loop
  succeed instead
