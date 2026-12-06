---
title: Combinators
nav_order: 2
has_children: true
---

# Combinators

Each keyword in a PARSE rule, and each type of value that can be a rule,
is handled by a **combinator**.  These are the ones PARSE uses unless you
give it others (`parse:combinators`).  Their descriptions follow the ones
in `default-combinators` in the interpreter's `uparse.r`.

### [Optional and Conditional](/docs/dialects/parse/combinators/conditions/)

Rules that may match nothing, that check without moving, or that decide whether an alternative goes on.

[`try`](/docs/dialects/parse/combinators/try/), [`optional` (`opt`)](/docs/dialects/parse/combinators/optional/), [`conditional` (`cond`)](/docs/dialects/parse/combinators/conditional/), [`veto`](/docs/dialects/parse/combinators/veto/), [`not`](/docs/dialects/parse/combinators/not/), [`ahead`](/docs/dialects/parse/combinators/ahead/), [`further`](/docs/dialects/parse/combinators/further/)

### [Looping](/docs/dialects/parse/combinators/looping/)

Rules that run another rule many times, and the rules that end loops early.

[`some`](/docs/dialects/parse/combinators/some/), [`while` `until`](/docs/dialects/parse/combinators/while/), [`cycle`](/docs/dialects/parse/combinators/cycle/), [`tally`](/docs/dialects/parse/combinators/tally/), [`repeat`](/docs/dialects/parse/combinators/repeat/), [`break`](/docs/dialects/parse/combinators/break/), [`stop`](/docs/dialects/parse/combinators/stop/), [`accept`](/docs/dialects/parse/combinators/accept/)

### [Matching Items](/docs/dialects/parse/combinators/items/)

Rules that match items of the input without saying exactly what they are.

[`one` (`@`), `two` ... `five`](/docs/dialects/parse/combinators/one/), [`next`](/docs/dialects/parse/combinators/next/), [`skip`](/docs/dialects/parse/combinators/skip/), [`literal` (`lit`)](/docs/dialects/parse/combinators/literal/), [`match`](/docs/dialects/parse/combinators/match/), [`any`](/docs/dialects/parse/combinators/any/)

### [Positions and Seeking](/docs/dialects/parse/combinators/positions/)

Rules that look for things further on, jump around, or report where parsing is.

[`to`](/docs/dialects/parse/combinators/to/), [`thru`](/docs/dialects/parse/combinators/thru/), [`between`](/docs/dialects/parse/combinators/between/), [`seek`](/docs/dialects/parse/combinators/seek/), [`<here>`](/docs/dialects/parse/combinators/here/), [`<end>`](/docs/dialects/parse/combinators/end/), [`<index>`](/docs/dialects/parse/combinators/index/), [`<input>` `<subinput>`](/docs/dialects/parse/combinators/input/), [`measure`](/docs/dialects/parse/combinators/measure/)

### [Building Results](/docs/dialects/parse/combinators/results/)

Rules that save, copy, collect and assemble values from what was matched.

[`word:`](/docs/dialects/parse/combinators/set-word/), [`across`](/docs/dialects/parse/combinators/across/), [`collect` `keep`](/docs/dialects/parse/combinators/collect/), [`accumulate`](/docs/dialects/parse/combinators/accumulate/), [`gather` `emit`](/docs/dialects/parse/combinators/gather/), [`just` `the`](/docs/dialects/parse/combinators/just/), [`spread`](/docs/dialects/parse/combinators/spread/)

### [Changing the Input](/docs/dialects/parse/combinators/changing/)

Rules that change the series being parsed, as parsing goes.

[`change`](/docs/dialects/parse/combinators/change/), [`remove`](/docs/dialects/parse/combinators/remove/), [`insert`](/docs/dialects/parse/combinators/insert/)

### [Nested Input](/docs/dialects/parse/combinators/nested/)

Rules that parse into a series inside the input, or produced by a rule.

[`subparse` `into`](/docs/dialects/parse/combinators/subparse/)

### [Running Code](/docs/dialects/parse/combinators/code/)

Rules that run ordinary code, or build rules with it.

[`(...)`](/docs/dialects/parse/combinators/group/), [`inline`](/docs/dialects/parse/combinators/inline/), [`/name`](/docs/dialects/parse/combinators/action/), [`panic`](/docs/dialects/parse/combinators/panic/)

### [Invisible Rules](/docs/dialects/parse/combinators/invisible/)

Rules that don't change the result of the block they're in.

[`elide`](/docs/dialects/parse/combinators/elide/), [`comment`](/docs/dialects/parse/combinators/comment/)

### [Values as Rules](/docs/dialects/parse/combinators/values/)

Values that aren't keywords are rules too.  How each type of value matches is up to its combinator.

[`[...]`](/docs/dialects/parse/combinators/block/), [`"text"`](/docs/dialects/parse/combinators/text/), [`#rune`](/docs/dialects/parse/combinators/rune/), [`#{...}`](/docs/dialects/parse/combinators/blob/), [`'value`](/docs/dialects/parse/combinators/quoted/), [`@value`](/docs/dialects/parse/combinators/pinned/), [`integer!`](/docs/dialects/parse/combinators/datatypes/), [bitset](/docs/dialects/parse/combinators/bitset/), [`10`](/docs/dialects/parse/combinators/integer/), [`word`](/docs/dialects/parse/combinators/word/)

`copy` and `set` aren't combinators any more.  They give an error saying
to use [ACROSS](/docs/dialects/parse/combinators/across/) and [SET-WORD!](/docs/dialects/parse/combinators/set-word/) instead.
