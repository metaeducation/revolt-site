---
title: SEEK
parent: Positions and Seeking
grand_parent: Combinators
nav_order: 4
---

# SEEK

Jumps to another position in the input.  The position can be one saved
earlier with `<here>`, or an index:

```
>> pos: null
== \~null~\  ; antiform (logic!)

>> parse "abcabc" [pos: <here>, "abc", seek (pos), across to <end>]
== "abcabc"

>> parse "abcdef" [seek (4) across to <end>]
== "def"
```

SEEK gives back the position it moved to.  A position has to be in the
same series being parsed.

## See Also

* `<here>` and `<index>`
