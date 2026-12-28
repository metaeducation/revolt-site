---
layout: native
title: TRAP
parent: Error Handling
grand_parent: Natives
permalink: /docs/natives/trap/
native: trap
spec: |
  "If passed FAILURE! antiform, tunnel it to RETURN in scope, else passthru"
  return: [any-value?]
  ^value [any-value? failure? hot-potato?]
---

TRAP passes a value through, unless it's a failure.  Then TRAP returns
that failure from the function it's in, right away.  It's for a failure
that's the caller's problem:

<!-- doctest: positive-test -->
```
second-or-fail: func [block] [
    let item: trap pick block 2
    return item
]
assert ['b = second-or-fail [a b c]]
assert [(rescue [second-or-fail [a]]).id = 'bad-pick]
```

Without the TRAP, the failure from PICK would be stored nowhere and
handled by nobody, so it would become a panic.  A caller couldn't handle
it, because [failures don't leak out of
functions](/docs/concepts/failure/#failures-dont-leak-out-of-functions)
unless the function returns them.

It does the job of Rust's `?` operator.  Written out longhand, `let x:
trap expression` is:

<!-- doctest: skip -->
```
let x: expression except (e -> [return fail e])
```

## Passing Along From Several Calls

A function with several steps that can fail puts a TRAP on each.  The
first one to fail decides what the function returns:

<!-- doctest: positive-test -->
```
trappy: func [] [
    let x: trap 1 * 0
    let y: trap 1 / 0
    return x + y
]
assert [(rescue [trappy]).id = 'zero-divide]
```

## TRAP Outside the Assignment

An assignment of a failure doesn't assign anything.  The failure passes
through it, and becomes the result of the assignment.  So TRAP can go on
the outside:

<!-- doctest: positive-test -->
```
trappy: func [{x y}] [
    trap (x: 1 * 0)
    trap (y: 1 / 0)
    return x + y
]
assert [(rescue [trappy]).id = 'zero-divide]
```

The interpreter's C code uses the same pattern.  It has a `trap` too,
which returns from the C function if the call it wraps failed, and it has
to be written on the outside.

## Which RETURN

TRAP returns with the RETURN of the function it's written in.  That's the
[definitional](/docs/concepts/definitionality/#definitional-return)
RETURN, found by binding, so TRAP doesn't need to be a keyword, and calling
it from inside a loop or a branch doesn't change where the failure goes.

A LAMBDA has no RETURN, and neither does code at the top level of a
script, so TRAP can't be used there:

<!-- doctest: negative-test match="can't find RETURN" -->
```
helper: lambda [] [trap fail "oops", <unreached>]
helper
```

## See Also

* [EXCEPT](/docs/natives/except/): handle the failure here instead
* [REQUIRE](/docs/natives/require/): treat the failure as a bug
* [Failure](/docs/concepts/failure/)
