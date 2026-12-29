---
layout: native
title: REQUIRE
parent: Error Handling
grand_parent: Natives
permalink: /docs/natives/require/
native: require
spec: |
  "If passed a failure antiform, panic on it, otherwise passthru"
  return: [any-value?]
  ^value [any-value? failure? hot-potato?]
---

REQUIRE passes a value through, unless it's a failure.  Then it panics.
It says "this can't fail here, and if it does, that's a bug":

<!-- doctest: positive-test -->
```
assert [10 = require 10]
```

<!-- doctest: negative-test match="boom" -->
```
require fail "boom"
```

Most places that receive a failure panic on it anyway, so REQUIRE isn't
needed often.  It's needed where a failure would otherwise be kept.

## Before LIFT or a `^` Variable

LIFT turns anything into a storable value, failures included.  That's what
it's for, but it means a failure there is held onto quietly, instead of
stopping anything:

<!-- doctest: positive-test -->
```
kept: lift pick [a b] 3   ; holds the failure, no panic
assert [failure? unlift kept]
```

REQUIRE in front makes sure that if what's being kept is a failure, it's
noticed right away:

<!-- doctest: negative-test match="bad-pick" -->
```
kept: lift require pick [a b] 3
```

A [`^` variable](/docs/datatypes/metaform/) also stores a failure as it
is.  The assignment then passes the failure along as its result, so it
still panics unless something handles it, but by then the variable holds
the failure:

<!-- doctest: positive-test -->
```
try ^item: pick [a b] 3
assert [failure? ^item]
```

With REQUIRE, the panic comes before the assignment, so the variable keeps
what it had:

<!-- doctest: positive-test -->
```
^item: 10
```

<!-- doctest: negative-test match="bad-pick" -->
```
^item: require pick [a b] 3
```

<!-- doctest: positive-test -->
```
assert [item = 10]
```

## See Also

* [TRAP](/docs/natives/trap/): pass the failure to the caller instead
* [Failure](/docs/concepts/failure/)
