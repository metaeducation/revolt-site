---
title: TEXT!
parent: Values as Rules
grand_parent: Combinators
nav_order: 2
---

# TEXT!

On text input, a TEXT! rule matches those characters.  It isn't
case-sensitive unless you use `parse:case`.  The result is the rule's
text, not the input's:

```
>> parse "Hello" ["hello"]
== "hello"
```

On a list, a TEXT! rule matches a TEXT! item, and the result is the item:

```
>> parse ["Hello"] ["hello"]
== "Hello"
```

On a BLOB!, it matches the text's UTF-8 bytes.

## See Also

* [RUNE!](/docs/dialects/parse/combinators/rune/), which matches
  case-sensitively
