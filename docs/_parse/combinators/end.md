---
title: END
parent: Positions and Seeking
grand_parent: Combinators
nav_order: 6
---

# `<end>`

Matches only at the end of the input.  It doesn't change the result of
the rule block it's in:

```
>> parse "abc" ["abc" <end>]
== "abc"
```

PARSE already requires the rules to reach the end of the input, so
`<end>` is mostly used with other rules: `to <end>` for "the rest of the
input", and `not <end>` for "there's more":

```
>> parse "abc" [across to <end>]
== "abc"

>> parse "ab" [some [not <end> one]]
== #b
```

## See Also

* [TO](/docs/dialects/parse/combinators/to/)
* [NOT](/docs/dialects/parse/combinators/not/)
