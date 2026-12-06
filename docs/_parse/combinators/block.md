---
title: BLOCK!
parent: Values as Rules
grand_parent: Combinators
nav_order: 1
---

# BLOCK!

A BLOCK! is a rule made of rules, matched one after another.  `|` separates
alternatives:

```
>> parse [a 1] [[word! | text!] integer!]
== 1
```

The result is the result of the last rule that has one.  How alternatives
and `||` work is covered in
[Sequencing](/docs/dialects/parse/concepts/sequencing/).

A BLOCK! held in a variable is used as a rule when the word is used in a
rule:

```
>> digits: [some any ["0" "1" "2" "3" "4" "5" "6" "7" "8" "9"]]
== [some any ["0" "1" "2" "3" "4" "5" "6" "7" "8" "9"]]

>> parse "2024" [digits]
== "4"
```

## See Also

* [Sequencing](/docs/dialects/parse/concepts/sequencing/)
* [WORD!](/docs/dialects/parse/combinators/word/)
