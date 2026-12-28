---
layout: native
title: FAIL
parent: Error Handling
grand_parent: Natives
permalink: /docs/natives/fail/
native: fail
spec: |
  "Make unstable failure antiform state (RESCUE, EXCEPT, TRY can intercept)"
  return: [failure?]
  reason [
      <hole> "non-specific failure"
      error! "already constructed error"
      @word! "invalid-arg error with variable name/value"
      text! "textual error message"
      block! "mixture of object error spec and message"
      word! path! url! "increasing specificity of error ID"
  ]
  :blame "Point to variable or parameter to blame"
      [word! frame!]
---

FAIL makes a [failure](/docs/concepts/failure/): an error that's returned
as a result, for the caller to deal with.  A function reports a problem by
returning one:

<!-- doctest: positive-test -->
```
half: func [n [integer!]] [
    if odd? n [return fail "Can't halve an odd number"]
    return n / 2
]
assert [5 = half 10]
assert [null = try half 7]
```

At the console, a failure that nothing handled is shown as one:

```
>> fail "oops"
** Failure: oops
```

FAIL itself doesn't stop anything.  It's PANIC that stops everything, and
a failure only turns into a panic if nobody handles it.

## What the Reason Can Be

A message as TEXT! is the simplest.  The ERROR! gets that `message`:

<!-- doctest: positive-test -->
```
e: rescue [fail "Not ready yet"]
assert [e.message = "Not ready yet"]
```

A WORD! gives the error an `id` instead, for code that wants to check what
went wrong without depending on the wording of a message:

<!-- doctest: positive-test -->
```
e: rescue [fail 'not-ready]
assert [e.id = 'not-ready]
```

An ERROR! made with MAKE is used as-is:

<!-- doctest: positive-test -->
```
e: make error! "custom"
assert [(rescue [fail e]).message = "custom"]
```

## FAIL and PANIC

The two take the same kinds of reasons.  The difference is who's allowed
to react.  A failure goes back to the caller, which can handle it.  A
panic can't be handled by ordinary code at all.  Use FAIL for problems a
caller could reasonably expect, like bad input, and PANIC for things that
mean the program is wrong.

## See Also

* [Failure](/docs/concepts/failure/): what failures are and why
* [TRAP](/docs/natives/trap/): pass along a failure from a call
* [ERROR!](/docs/datatypes/error/): the object inside a failure
