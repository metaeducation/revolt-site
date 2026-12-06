---
title: PANIC
parent: Running Code
grand_parent: Combinators
nav_order: 4
---

# PANIC

Stops the parse with an error.  The message is a block or text that
follows, and the error says where in the input it happened:

<!-- doctest: negative-test match="Expected a number here" -->
```
parse [a b c] [some word!, integer! | panic "Expected a number here"]
```

Use it for input that is wrong in a way no other alternative could fix.
A mismatch would only say that PARSE didn't match.

## See Also

* [Mismatches](/docs/dialects/parse/concepts/mismatches/)
