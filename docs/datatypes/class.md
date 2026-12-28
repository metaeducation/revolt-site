---
layout: datatype
title: CLASS!
parent: Antiform Types
grand_parent: Datatypes
nav_order: 8
permalink: /docs/datatypes/class/
datatype: class!
antiform-of: object!
stable: true
summary: schema for derived objects using the same layout
sample: "error!"
---

A CLASS! is the type of an object that was made from a class.  Where a
[KIND!](/docs/datatypes/kind/) says what a value is built from, a class
says which family of objects it belongs to.  A class is the antiform of
an [OBJECT!](/docs/datatypes/object/): the object's fields are the
schema that every member of the class has.

{: .warning }
> Classes are new, and mostly a direction rather than a finished feature.
> So far there is exactly one, [ERROR!](/docs/datatypes/error/), and it is
> built into the interpreter.  There is no way yet to define your own.

The word `error!` holds the class of all errors.  TYPE OF an error gives
that class, while KIND OF still says it's an object:

```
>> class? error!
== \~okay~\  ; antiform (logic!)

>> type of error!
== \~{class!}~\  ; antiform (kind!)

>> e: make error! "oops"

>> (type of e) = error!
== \~okay~\  ; antiform (logic!)

>> kind of e
== \~{object!}~\  ; antiform (kind!)
```

## Why Classes

Historical Rebol had ERROR! and PORT! as separate built-in datatypes,
though both were really objects with a fixed set of fields.  Making them
datatypes was the only way to let a function's spec accept "an error" or
"a port", because there was no other kind of type.  And there was no way
for users to do the same for their own objects.

Classes are meant to be that other kind of type.  The idea, as it's
planned:

* **A class is identified by identity.**  Checking whether a value is of
  a class compares the class itself, never the names or values of fields,
  so it costs no more than checking a kind.

* **Deriving from an object fixes its fields.**  Every object of a class
  must have the class's fields, so once an object has been derived from,
  it can't gain new ones.  Otherwise two objects reporting the same class
  could disagree about what fields it has.

* **OBJECT! is the root.**  A plain object, not derived from anything,
  has the kind OBJECT! as its type.

* **Some former datatypes become classes.**  ERROR! was first.  PORT!
  and others that were built-in object-like types are expected to follow.

Because the antiform of ERROR! is now its class, a
[failure](/docs/concepts/failure/) can no longer be the antiform of an
error, and is made another way.

## See Also

* [KIND!](/docs/datatypes/kind/) -- the fundamental types
* [OBJECT!](/docs/datatypes/object/) -- what classes are made of
* [ERROR!](/docs/datatypes/error/) -- the one class so far
