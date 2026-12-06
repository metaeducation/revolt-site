---
title: WHILE
parent: Looping
grand_parent: Combinators
nav_order: 2
---

# WHILE

Takes a condition rule and a body rule.  Each time around, the condition
is matched; if it fails, the loop ends.  If it matches, the body runs
next.  WHILE gives back the body's last result.

```
>> parse [1 a 2 b 3 c] [while integer! word!]
== c
```

The condition moves through the input when it matches.  To check without
moving, use AHEAD:

```
>> parse [1 2 3] [while ahead integer! one]
== 3
```

A WHILE whose condition never matches succeeds without running the body.

Historical PARSE's WHILE was a one-rule "zero or more" loop.  For that,
use `try some` (or `opt some`).

## UNTIL

UNTIL is the opposite: it runs the body until the condition matches,
stopping after the condition's match.  (On text, ONE gives back a RUNE!.)

```
>> parse "aaab" [until "b" one]
== #a
```

## See Also

* [SOME](/docs/dialects/parse/combinators/some/)
* [BREAK](/docs/dialects/parse/combinators/break/) and
  [STOP](/docs/dialects/parse/combinators/stop/)
