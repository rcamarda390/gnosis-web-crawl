---
title: "typing — Support for type hints: Special typing primitives (cont. 36)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/typing.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use typing — Support for type hints: Special typing primitives (cont. 36)."
relates_to:
  - by-subject/python/3/python-3-library-typing.md
  - by-subject/python/3/python-3-library-typing-26.md
  - by-subject/python/3/python-3-library-typing-28.md
---

# typing — Support for type hints

> Source: https://docs.python.org/3/library/typing.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use typing — Support for type hints: Special typing primitives (cont. 36).

## Special typing primitives (cont. 36)

A TypedDict can be introspected via [annotationlib.get_annotations()](https://docs.python.org/3/library/annotationlib.html#annotationlib.get_annotations) (see [Annotations Best Practices](https://docs.python.org/3/howto/annotations.html#annotations-howto) for more information on annotations best practices) and the following attributes:   __total__

Point2D.__total__ gives the value of the total argument. Example:

```
>>> from typing import TypedDict
>>> class Point2D(TypedDict): pass
>>> Point2D.__total__
True
>>> class Point2D(TypedDict, total=False): pass
>>> Point2D.__total__
False
>>> class Point3D(Point2D): pass
>>> Point3D.__total__
True

```

This attribute reflects only the value of the total argument to the current TypedDict class, not whether the class is semantically total. For example, a TypedDict with __total__ set to True may have keys marked with NotRequired, or it may inherit from another TypedDict with total=False. Therefore, it is generally better to use __required_keys__ and __optional_keys__ for introspection.    __required_keys__

Added in version 3.9.     __optional_keys__

Point2D.__required_keys__ and Point2D.__optional_keys__ return [frozenset](https://docs.python.org/3/builtins/stdtypes.html#frozenset) objects containing required and non-required keys, respectively.

Keys marked with Required will always appear in __required_keys__ and keys marked with NotRequired will always appear in __optional_keys__.

For backwards compatibility with Python 3.10 and below, it is also possible to use inheritance to declare both required and non-required keys in the same TypedDict. This is done by declaring a TypedDict with one value for the total argument and then inheriting from it in another TypedDict with a different value for total:

## Special typing primitives (cont. 37)

```
>>> class Point2D(TypedDict, total=False):
...     x: int
...     y: int
...
>>> class Point3D(Point2D):
...     z: int
...
>>> Point3D.__required_keys__ == frozenset({'z'})
True
>>> Point3D.__optional_keys__ == frozenset({'x', 'y'})
True

```

Added in version 3.9.

Note

If from __future__ import annotations is used or if annotations are given as strings, annotations are not evaluated when the TypedDict is defined. Therefore, the runtime introspection that __required_keys__ and __optional_keys__ rely on may not work properly, and the values of the attributes may be incorrect.     __readonly_keys__

A [frozenset](https://docs.python.org/3/builtins/stdtypes.html#frozenset) containing the names of all read-only keys. Keys are read-only if they carry the ReadOnly qualifier.

Added in version 3.13.     __mutable_keys__

A [frozenset](https://docs.python.org/3/builtins/stdtypes.html#frozenset) containing the names of all mutable keys. Keys are mutable if they do not carry the ReadOnly qualifier.

Added in version 3.13.     __closed__

The value of the closed class argument. It can be True, False, or [None](https://docs.python.org/3/builtins/constants.html#None).    __extra_items__

The value of the extra_items class argument. It can be a valid type or NoExtraItems.

See the [TypedDict](https://typing.python.org/en/latest/spec/typeddict.html#typeddict) section in the typing documentation for more examples and detailed rules.

Added in version 3.8.

Changed in version 3.9: TypedDict is now a function rather than a class. It can still be used as a class base, as described above.

Changed in version 3.11: Added support for marking individual keys as Required or NotRequired. See [PEP 655](https://peps.python.org/pep-0655/).

Changed in version 3.11: Added support for generic TypedDicts.

Changed in version 3.13: Removed support for the keyword-argument method of creating TypedDicts.

## Special typing primitives (cont. 38)

Changed in version 3.13: Support for the ReadOnly qualifier was added. See [PEP 705](https://peps.python.org/pep-0705/).

Changed in version 3.15: Support for the closed and extra_items class arguments was added. See [PEP 728](https://peps.python.org/pep-0728/).
