---
title: PINNED!
parent: Values as Rules
grand_parent: Combinators
nav_order: 6
---

# PINNED!

A pinned word or tuple matches what its variable holds, literally.
Without the `@`, a variable holding a BLOCK! would be used as a rule:

```
>> rule: [some "a"]
== [some "a"]

>> parse [[some "a"] [some "a"]] [some @rule]
== [some "a"]
```

A pinned GROUP! matches what its code gives back:

```
>> parse [1 1 1] [some @(3 - 2)]
== 1
```

A pinned BLOCK! runs the block as a rule, then matches its result:

```
>> parse [1 1 1 2] [@[some @(3 - 2), (1 + 1)]]
== 2
```

A lone `@` isn't pinned anything: it's [ONE](/docs/dialects/parse/combinators/one/).

## See Also

* [QUOTED!](/docs/dialects/parse/combinators/quoted/)
* [WORD!](/docs/dialects/parse/combinators/word/)
