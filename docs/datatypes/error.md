---
layout: datatype
title: ERROR!
parent: Fundamental Types
grand_parent: Datatypes
nav_order: 22
permalink: /docs/datatypes/error/
datatype: error!
summary: 'context with id, arguments, and stack origin'
---

A context describing an error: its `id`, `message`, and where it happened.  As a plain value it can be stored and inspected like any object.

ERROR! is not a fundamental type: it's a [CLASS!](/docs/datatypes/class/).
An error is an OBJECT! with a fixed set of fields, and its TYPE OF is the
class that the word `error!` holds:

```
>> e: make error! "custom"

>> kind of e
== \~{object!}~\  ; antiform (kind!)

>> (type of e) = error!
== \~okay~\  ; antiform (logic!)
```

An error that is being returned, and must be dealt with, is a
[failure](/docs/concepts/failure/).
