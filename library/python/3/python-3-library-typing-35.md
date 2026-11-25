---
title: "typing — Support for type hints: Introspection helpers   typing.get_type_hints(obj, globalns=None, localns=None, include"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/typing.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use typing — Support for type hints: Introspection helpers   typing.get_type_hints(obj, globalns=None, localns=None, include."
relates_to:
  - by-subject/python/3/python-3-library-typing.md
  - by-subject/python/3/python-3-library-typing-34.md
  - by-subject/python/3/python-3-library-typing-36.md
---

# typing — Support for type hints

> Source: https://docs.python.org/3/library/typing.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use typing — Support for type hints: Introspection helpers   typing.get_type_hints(obj, globalns=None, localns=None, include.

## Introspection helpers   typing.get_type_hints(obj, globalns=None, localns=None, include_extras=False, *, format=Format.VALUE) (cont. 4)

See the documentation for [annotationlib.ForwardRef.evaluate()](https://docs.python.org/3/library/annotationlib.html#annotationlib.ForwardRef.evaluate) for the meaning of the owner, globals, locals, type_params, and format parameters.

Caution

This function may execute arbitrary code contained in annotations. See [Security implications of introspecting annotations](https://docs.python.org/3/library/annotationlib.html#annotationlib-security) for more information.

Added in version 3.14.     typing.NoDefault

A sentinel object used to indicate that a type parameter has no default value. For example:

```
>>> T = TypeVar("T")
>>> T.__default__ is typing.NoDefault
True
>>> S = TypeVar("S", default=None)
>>> S.__default__ is None
True

```

Added in version 3.13.     typing.NoExtraItems

A [sentinel](https://docs.python.org/3/builtins/functions.html#sentinel) object used to indicate that a TypedDict does not have the extra_items class argument.

```
>>> from typing import TypedDict, NoExtraItems
>>> class Point(TypedDict):
...     x: int
...     y: int
...
>>> Point.__extra_items__ is NoExtraItems
True

```

## Constant   typing.TYPE_CHECKING

A special constant that is assumed to be True by static type checkers. It’s False at runtime.

A module which is expensive to import, and which only contain types used for typing annotations, can be safely imported inside an if TYPE_CHECKING: block. This prevents the module from actually being imported at runtime; annotations aren’t eagerly evaluated (see [PEP 649](https://peps.python.org/pep-0649/)) so using undefined symbols in annotations is harmless–as long as you don’t later examine them. Your static type analysis tool will set TYPE_CHECKING to True during static type analysis, which means the module will be imported and the types will be checked properly during such analysis.

Usage:

```
if TYPE_CHECKING:
    import expensive_mod

def fun(arg: expensive_mod.SomeType) -> None:
    local_var: expensive_mod.AnotherType = other_fun()

```

If you occasionally need to examine type annotations at runtime which may contain undefined symbols, use [annotationlib.get_annotations()](https://docs.python.org/3/library/annotationlib.html#annotationlib.get_annotations) with a format parameter of [annotationlib.Format.STRING](https://docs.python.org/3/library/annotationlib.html#annotationlib.Format.STRING) or [annotationlib.Format.FORWARDREF](https://docs.python.org/3/library/annotationlib.html#annotationlib.Format.FORWARDREF) to safely retrieve the annotations without raising [NameError](https://docs.python.org/3/builtins/exceptions.html#NameError).

Added in version 3.5.2.
