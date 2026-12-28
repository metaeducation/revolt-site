---
layout: native
title: TRY
parent: Error Handling
grand_parent: Natives
permalink: /docs/natives/try/
native: try
spec: |
  "Suppress PANIC escalation from PANIC!s and 'hot potatoes', return NULL"
  return: [<null> any-value?]
  ^value '[<veto> any-value? failure? hot-potato?]
---

TRY turns a failure into NULL, and passes anything else through.  It's for
when a failure just means "there's no answer":

```
>> try pick [a b] 3
== \~null~\  ; antiform (logic!)

>> try pick [a b] 1
== a
```

Since NULL is what ELSE, ALL, ANY and the other conditionals react to,
TRY is how a failure joins in with them:

```
>> (try pick [a b] 3) else [<no-such-item>]
== <no-such-item>
```

The group matters.  ELSE is [deferred](/docs/concepts/infix/#deferred), so
without the group it would attach to PICK, and see the failure before TRY
did:

<!-- doctest: negative-test match="cannot pick" -->
```
try pick [a b] 3 else [<no-such-item>]
```

## Only Failures

TRY reacts to a failure returned by the expression it's given.  It doesn't
react to a panic, so a typo, or a bug inside a function, isn't turned into
NULL:

<!-- doctest: negative-test match="no-binding" -->
```
try prnit "hello"
```

This is the difference from TRY and ATTEMPT in historical Rebol, which
caught any error at all and so hid bugs.  See
[Failure](/docs/concepts/failure/#the-problem-with-catching-everything).

## See Also

* [EXCEPT](/docs/natives/except/): handle a failure with a branch
* [Failure](/docs/concepts/failure/)
