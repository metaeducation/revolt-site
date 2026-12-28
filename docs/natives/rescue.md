---
layout: native
title: RESCUE
parent: Error Handling
grand_parent: Natives
permalink: /docs/natives/rescue/
native: rescue
spec: |
  "If evaluation returns an antiform error, return as error, else NULL"
  []: [<null> error!]
  code [block!]
---

RESCUE runs a block.  If an expression in it fails, RESCUE stops there and
gives back the ERROR! (a plain object, which can be stored and inspected).
If none fails, it gives NULL:

```
>> e: rescue [1 / 0]

>> e.id
== zero-divide

>> rescue [1 + 1]
== \~null~\  ; antiform (logic!)
```

The rest of the block doesn't run once there's a failure:

<!-- doctest: positive-test -->
```
ran: copy []
e: rescue [
    append ran 1
    fail "stop here"
    append ran 2
]
assert [e.message = "stop here"]
assert [ran = [1]]
```

Since it gives NULL when nothing failed, it reads well with THEN:

<!-- doctest: positive-test -->
```
log: copy []
rescue [1 / 0] then (e -> [append log e.id])
assert [log = [zero-divide]]
```

## Only the Block's Own Failures

RESCUE reacts to failures from the expressions written in the block.  It
doesn't react to panics from anywhere inside them.  A typo is a panic, so
RESCUE doesn't hide it:

<!-- doctest: negative-test match="no-binding" -->
```
rescue [prnit "hello"]
```

There is a function that intercepts panics, `sys.util/recover`, used by
the test suite and the console.  It's kept out of the main library on
purpose: when a panic happens, there's very little a program can know
about what state things were left in.

## See Also

* [EXCEPT](/docs/natives/except/): handle a failure from one expression
* [Failure](/docs/concepts/failure/)
