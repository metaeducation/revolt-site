---
layout: default
title: Error Handling
parent: Natives
has_children: true
permalink: /docs/natives/error-handling/
---

# Error Handling

The functions for making and reacting to failures.

A *failure* is an error that a function returns to its caller, as a
result.  A *panic* is an abrupt stop that ordinary code can't handle.
Everything on these pages works with failures, and none of it hides a
panic, so a typo or a bug inside a function can't be mistaken for that
function reporting a problem.  [Failure](/docs/concepts/failure/)
explains why the two are kept apart.

| | What it does |
|---|---|
| [FAIL](/docs/natives/fail/) | Makes a failure from a message, an id, or an ERROR! |
| [TRY](/docs/natives/try/) | Turns a failure into NULL |
| [EXCEPT](/docs/natives/except/) | Runs a branch if the expression on its left failed |
| [TRAP](/docs/natives/trap/) | Returns a failure from the current function, passes anything else |
| [REQUIRE](/docs/natives/require/) | Turns a failure into a panic, passes anything else |
| [RESCUE](/docs/natives/rescue/) | Runs a block, gives back the ERROR! of a failure in it, or NULL |

Which one to reach for depends on what the failure means where you are:

* **"No answer" is a fine answer:** TRY, then ELSE or ALL to supply a
  default.

* **The failure needs specific handling:** EXCEPT, whose branch can look
  at the ERROR!.

* **It's my caller's problem:** TRAP, or `return` the call that failed.

* **It can't happen, and if it does it's a bug:** REQUIRE.
