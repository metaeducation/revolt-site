---
title: FURTHER
parent: Optional and Conditional
grand_parent: Combinators
nav_order: 7
---

# FURTHER

Runs a rule, and fails if the rule succeeded without moving through the
input.  Otherwise it passes the rule's result through:

```
>> parse "aab" [further some "a" "b"]
== "b"
```

This matters for rules that can succeed without matching anything, like
TRY or OPTIONAL.  `try some "b"` succeeds on `"aaa"` (with NULL), but
`further try some "b"` doesn't:

```
>> parse "aaa" [try some "b" some "a"]
== "a"

>> parse "aaa" [opt further try some "b" some "a"]
== "a"
```

## Loops That Make Progress

Historical PARSE had both ANY and WHILE as "zero or more" loops, which
differed in whether each pass had to advance the input.  In Revolt, `try
some` loops, and FURTHER gives the progress requirement when you want it.

## See Also

* [SOME](/docs/dialects/parse/combinators/some/)
* [TRY](/docs/dialects/parse/combinators/try/)
