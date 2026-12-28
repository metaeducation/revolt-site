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

LIFT turns anything into a storable value, failures included.  So does
assigning to a [`^` variable](/docs/datatypes/metaform/).  That's what
they're for, but it means a failure there is held onto quietly, instead of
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
^item: require pick [a b] 3
```

## See Also

* [TRAP](/docs/natives/trap/): pass the failure to the caller instead
* [Failure](/docs/concepts/failure/)
