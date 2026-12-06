---
title: SET-WORD!
parent: Building Results
grand_parent: Combinators
nav_order: 1
---

# SET-WORD!

A SET-WORD! before a rule saves the rule's result in a variable, if the
rule matches:

```
>> num: null
== \~null~\  ; antiform (logic!)

>> parse [a 10] [word! num: integer!]
== 10

>> num
== 10
```

If the rule doesn't match, the variable is left as it was:

```
>> word: null
== \~null~\  ; antiform (logic!)

>> parse [10] [word: try word!, integer!]
== 10

>> word
== \~null~\  ; antiform (logic!)
```

Here the variable got NULL from [TRY](/docs/dialects/parse/combinators/try/),
which did match.

What's saved is the rule's *result*.  To save the stretch of input a rule
matched, use [ACROSS](/docs/dialects/parse/combinators/across/).  To save
a position, use [`<here>`](/docs/dialects/parse/combinators/here/).

The variable has to exist already.  Assigning to a word with no variable
behind it fails the match.

## SET and COPY

Historical PARSE used `set x rule` and `copy x rule`.  In Revolt, `set` and
`copy` in a rule give errors pointing to SET-WORD! and ACROSS.

## See Also

* [Synthesis](/docs/dialects/parse/concepts/synthesis/)
