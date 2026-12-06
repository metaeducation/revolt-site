---
title: ANY
parent: Matching Items
grand_parent: Combinators
nav_order: 6
---

# ANY

Takes a block, and treats each item in it as an alternative rule.  It's
like writing them with `|` between them:

```
>> parse "ab" [some any ["a" "b"]]
== "b"

>> parse ["foo" <baz> 3] [some any [tag! integer! text!]]
== 3
```

The block can come from a GROUP!, which makes it easy to build the
alternatives in code:

```
>> parse "ab" [some any (["a" "b"])]
== "b"
```

## Not a Loop

In historical PARSE, ANY meant "zero or more".  That's `try some` (or `opt
some`) now.  ANY took the meaning its name suggests: any one of these.

## See Also

* [Sequencing](/docs/dialects/parse/concepts/sequencing/)
