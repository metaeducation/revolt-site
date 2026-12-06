---
title: Values as Rules
parent: Combinators
nav_order: 10
has_children: true
---

# Values as Rules

Values that aren't keywords are rules too.  How each type of value matches is up to its combinator.

| Combinator | What it does |
|---|---|
| [`[...]`](/docs/dialects/parse/combinators/block/) | Rules in sequence, with `|` alternatives |
| [`"text"`](/docs/dialects/parse/combinators/text/) | Match text (case-insensitive by default) |
| [`#rune`](/docs/dialects/parse/combinators/rune/) | Match characters (case-sensitive) |
| [`#{...}`](/docs/dialects/parse/combinators/blob/) | Match bytes |
| [`'value`](/docs/dialects/parse/combinators/quoted/) | Match a value literally |
| [`@value`](/docs/dialects/parse/combinators/pinned/) | Match what a variable, group or block gives, literally |
| [`integer!`](/docs/dialects/parse/combinators/datatypes/) | Match a value of a type (transcoded, for text) |
| [bitset](/docs/dialects/parse/combinators/bitset/) | Match one character or byte in the set |
| [`10`](/docs/dialects/parse/combinators/integer/) | Give back the integer (see REPEAT for counts) |
| [`word`](/docs/dialects/parse/combinators/word/) | Use the rule a variable holds |
