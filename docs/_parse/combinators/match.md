---
title: MATCH
parent: Matching Items
grand_parent: Combinators
nav_order: 5
---

# MATCH

Matches one item of the input against a type specification, the same kind
used for a function's arguments.  It gives back the item:

```
>> parse [1020 <foo> 304] [some match [tag! even?]]
== 304
```

This lets checks like `even?` be used in a rule.  The spec can also come
from a GROUP!:

```
>> parse [1020 <foo> 304] [some match ([tag! even?])]
== 304
```

## See Also

* [Datatypes as Rules](/docs/dialects/parse/combinators/datatypes/)
