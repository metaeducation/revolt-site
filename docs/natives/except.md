---
layout: native
title: EXCEPT
parent: Error Handling
grand_parent: Natives
permalink: /docs/natives/except/
native: except
spec: |
  "If LEFT is FAILURE! then return BRANCH evaluation, else return LEFT"
  return: [any-value?]
  ^left [any-value?]
  @branch [any-branch?]
---

EXCEPT is like [ELSE](/docs/natives/else/), for failures.  If the
expression on its left failed, it runs its branch.  Otherwise it passes
the value along:

```
>> fail "oops" except [<handled>]
== <handled>

>> 10 except [<not-run>]
== 10
```

## Looking at the Error

If the branch is a function, it gets the failure's ERROR!, as a plain
object it can inspect:

```
>> fail "oops" except (e -> [e.message])
== "oops"

>> pick [a b] 3 except (e -> [e.id])
== bad-pick
```

The group around the function is needed.  Without it, the `->` would take
everything to its left as its argument.

## Chaining

EXCEPT is [deferred infix](/docs/concepts/infix/#deferred), like THEN and
ELSE, and chains with them.  THEN passes a failure along, so an EXCEPT
after it sees it:

```
>> fail "oops" then [<then>] except [<except>]
== <except>
```

ELSE doesn't pass a failure along: it [panics on
one](/docs/concepts/failure/#a-failure-cant-be-ignored), so that an ELSE
meant for NULL can't swallow it by accident.  Put the EXCEPT first:

```
>> fail "oops" except [<except>] else [<else>]
== <except>
```

A branch can fail too, and a later EXCEPT will see that failure instead:

```
>> fail "first" except [fail "second"] except (e -> [e.message])
== "second"
```

## See Also

* [TRY](/docs/natives/try/): when the failure just means NULL
* [ELSE](/docs/natives/else/), [THEN](/docs/natives/then/)
* [Failure](/docs/concepts/failure/)
