---
title: NOT
parent: Optional and Conditional
grand_parent: Combinators
nav_order: 5
---

# NOT

Runs a rule "in the negated sense".  This only works with rules that know
how to be negated, which each combinator decides for itself.

In historical PARSE, NOT meant NOT AHEAD: it never moved through the input.
In Revolt, a negated rule *can* move through the input.  `not integer!`
matches one item that isn't an INTEGER!:

```
>> parse ["a"] [not integer!]
== "a"
```

`not ahead` is the way to check without moving:

```
>> parse ["a"] [not ahead integer!, text!]
== "a"
```

`not <end>` matches when there's still input left, without moving:

```
>> parse "ab" [not <end> "ab"]
== "ab"
```

## Rules That Can't Be Negated

Using NOT on a rule that can't be negated is an error, not a mismatch.
That includes SOME, BLOCK! rules, and TEXT! rules:

<!-- doctest: negative-test match="non-negatable" -->
```
parse ["a"] [not some integer!]
```

<!-- doctest: negative-test match="non-negatable" -->
```
parse "a" [not "b" one]
```

## See Also

* [AHEAD](/docs/dialects/parse/combinators/ahead/)
