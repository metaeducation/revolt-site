---
title: HERE
parent: Positions and Seeking
grand_parent: Combinators
nav_order: 5
---

# `<here>`

Gives back the current position in the input, without moving.  Use it to
save a position in a variable:

```
>> pos: null
== \~null~\  ; antiform (logic!)

>> parse "abc" ["a" pos: <here> to <end>]
== \~()~\  ; antiform (void!)

>> pos
== "bc"
```

Historical PARSE used a SET-WORD! on its own (`pos:`) for this.

## See Also

* [SEEK](/docs/dialects/parse/combinators/seek/), to go back to a saved
  position
* [`<index>`](/docs/dialects/parse/combinators/index/)
