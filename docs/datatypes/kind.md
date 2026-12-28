---
layout: datatype
title: KIND!
parent: Antiform Types
grand_parent: Datatypes
nav_order: 3
permalink: /docs/datatypes/kind/
datatype: kind!
antiform-of: fence!
stable: true
summary: the fundamental type of a value expressed as an antiform
sample: "type of 1"
---

A KIND! is the fundamental type of a value: what it's built from, such as
INTEGER!, TEXT! or BLOCK!.  `TYPE OF` gives one for most values, and the
words ending in `!` hold them:

```
>> type of 1
== \~{integer!}~\  ; antiform (kind!)

>> integer!
== \~{integer!}~\  ; antiform (kind!)

>> integer! = type of 1
== \~okay~\  ; antiform (logic!)

>> type of type of 1
== \~{kind!}~\  ; antiform (kind!)
```

Being an antiform of a FENCE!, a kind can't itself be put in a list.
Its quasiform can, and evaluates back to the kind:

```
>> lift integer!
== ~{integer!}~

>> first [~{integer!}~]
== ~{integer!}~

>> type of unlift first [~{block!}~]
== \~{kind!}~\  ; antiform (kind!)
```

## Checking Types

The `?` functions answer for one type.  `MATCH` returns the value if it
has one of the given types and `~null~` if not; `ENSURE` returns the
value or panics:

```
>> integer? 1
== \~okay~\  ; antiform (logic!)

>> match [integer! text!] "abc"
== "abc"

>> match [integer! text!] 1.5
== \~null~\  ; antiform (logic!)

>> ensure integer! 1
== 1

>> ensure integer! "x"
** PANIC: ENSURE of ~{integer!}~ failed with argument of type ~{text!}~
```

Since kinds compare equal to themselves, `SWITCH` can dispatch on
one:

```
>> switch type of "abc" [text! [<text>] integer! [<int>]]
== <text>
```

Type constraints such as `ANY-LIST?` or `ANY-NUMBER?` answer for a family
of types; see [Datatypes](/docs/datatypes/#type-constraints).

## Making Values From Types

`MAKE` builds a new value of a type, and `TO` converts one:

```
>> make block! 3
== []

>> make text! 10
== ""

>> to integer! "10"
== 10

>> to block! "a b"
== [a b]

>> to word! "hello"
== hello
```

## Kinds Are Values

```
>> kind? integer!
== \~okay~\  ; antiform (logic!)

>> kind? 1
== \~null~\  ; antiform (logic!)

>> t: type of 1.5
== \~{decimal!}~\  ; antiform (kind!)

>> t = decimal!
== \~okay~\  ; antiform (logic!)
```

## Kinds and Classes

TYPE OF doesn't always give a kind.  An object made by deriving from a
[CLASS!](/docs/datatypes/class/) has that class as its type, while KIND OF
still says what it's built from.  Errors are the example:

```
>> kind of make error! "oops"
== \~{object!}~\  ; antiform (kind!)

>> (type of make error! "oops") = error!
== \~okay~\  ; antiform (logic!)
```

So TYPE OF answers "what is this?" in the most specific way available,
and KIND OF answers "what is it made of?".  For most values the two are
the same.

This type used to be called DATATYPE!, and DATATYPE? is now KIND?.

## See Also

* [CLASS!](/docs/datatypes/class/) -- the type of a derived object
* [Datatypes](/docs/datatypes/) -- the list of types
* [Isotopes](/docs/concepts/isotopes/) -- the general mechanism
