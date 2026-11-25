---
title: "typing — Support for type hints: Special typing primitives (cont. 26)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/typing.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use typing — Support for type hints: Special typing primitives (cont. 26)."
relates_to:
  - by-subject/python/3/python-3-library-typing.md
  - by-subject/python/3/python-3-library-typing-21.md
  - by-subject/python/3/python-3-library-typing-23.md
---

# typing — Support for type hints

> Source: https://docs.python.org/3/library/typing.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use typing — Support for type hints: Special typing primitives (cont. 26).

## Special typing primitives (cont. 26)

Return whether or not the parameter specification has a default value. This is equivalent to checking whether __default__ is not the typing.NoDefault singleton, except that it does not force evaluation of the [lazily evaluated](https://docs.python.org/3/reference/executionmodel.html#lazy-evaluation) default value.

Added in version 3.13.

Parameter specification variables created with covariant=True or contravariant=True can be used to declare covariant or contravariant generic types. The bound argument is also accepted, similar to TypeVar. However the actual semantics of these keywords are yet to be decided.

Added in version 3.10.

Changed in version 3.12: Parameter specifications can now be declared using the [type parameter](https://docs.python.org/3/reference/compound_stmts.html#type-params) syntax introduced by [PEP 695](https://peps.python.org/pep-0695/).

Changed in version 3.13: Support for default values was added.

Note

Only parameter specification variables defined in global scope can be pickled.

See also
- [PEP 612](https://peps.python.org/pep-0612/) – Parameter Specification Variables (the PEP which introduced ParamSpec and Concatenate)
- Concatenate
- Annotating callable objects      class typing.ParamSpecArgs  class typing.ParamSpecKwargs

Arguments and keyword arguments attributes of a ParamSpec. The P.args attribute of a ParamSpec is an instance of ParamSpecArgs, and P.kwargs is an instance of ParamSpecKwargs. They are intended for runtime introspection and have no special meaning to static type checkers.

Calling get_origin() on either of these objects will return the original ParamSpec:

```
>>> from typing import ParamSpec, get_origin
>>> P = ParamSpec("P")
>>> get_origin(P.args) is P
True
>>> get_origin(P.kwargs) is P
True

```

## Special typing primitives (cont. 27)

Added in version 3.10.     class typing.TypeAliasType(name, value, *, type_params=(), qualname=None)

The type of type aliases created through the [type](https://docs.python.org/3/reference/simple_stmts.html#type) statement.

Example:

```
>>> type Alias = int
>>> type(Alias)
<class 'typing.TypeAliasType'>

```

Added in version 3.12.    __name__

The name of the type alias:

```
>>> type Alias = int
>>> Alias.__name__
'Alias'

```

     __qualname__

The [qualified name](https://docs.python.org/3/glossary.html#term-qualified-name) of the type alias:

```
>>> class Class:
...     type Alias = int
...
>>> Class.Alias.__qualname__
'Class.Alias'

```

Added in version 3.15.     __module__

The name of the module in which the type alias was defined:

```
>>> type Alias = int
>>> Alias.__module__
'__main__'

```

This attribute is writable.

Changed in version 3.15: The attribute is now writable.     __type_params__

The type parameters of the type alias, or an empty tuple if the alias is not generic:

```
>>> type ListOrSet[T] = list[T] | set[T]
>>> ListOrSet.__type_params__
(T,)
>>> type NotGeneric = int
>>> NotGeneric.__type_params__
()

```

     __value__

The type alias’s value. This is [lazily evaluated](https://docs.python.org/3/reference/executionmodel.html#lazy-evaluation), so names used in the definition of the alias are not resolved until the __value__ attribute is accessed:

```
>>> type Mutually = Recursive
>>> type Recursive = Mutually
>>> Mutually
Mutually
>>> Recursive
Recursive
>>> Mutually.__value__
Recursive
>>> Recursive.__value__
Mutually

```

     evaluate_value()
