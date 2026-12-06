---
title: QUOTED!
parent: Values as Rules
grand_parent: Combinators
nav_order: 5
---

# QUOTED!

A quoted value matches the value, literally.  On a list, the result is the
matched value:

```
>> parse [a 10 (b c)] ['a '10 '(b c)]
== (b c)
```

On text, it matches the value's molded form:

```
>> parse "<a> 100" ['<a> space '100]
== 100
```

On a list, `not 'x` matches any one item other than `x`:

```
>> parse [a b] [not 'c, 'b]
== b
```

## See Also

* [LITERAL](/docs/dialects/parse/combinators/literal/)
* [PINNED!](/docs/dialects/parse/combinators/pinned/)
