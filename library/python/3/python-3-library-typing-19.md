---
title: "typing — Support for type hints: Special typing primitives (cont. 20)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/typing.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use typing — Support for type hints: Special typing primitives (cont. 20)."
relates_to:
  - by-subject/python/3/python-3-library-typing.md
  - by-subject/python/3/python-3-library-typing-18.md
  - by-subject/python/3/python-3-library-typing-20.md
---

# typing — Support for type hints

> Source: https://docs.python.org/3/library/typing.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use typing — Support for type hints: Special typing primitives (cont. 20).

## Special typing primitives (cont. 20)

An [evaluate function](https://docs.python.org/3/glossary.html#term-evaluate-function) corresponding to the __default__ attribute. When called directly, this method supports only the [VALUE](https://docs.python.org/3/library/annotationlib.html#annotationlib.Format.VALUE) format, which is equivalent to accessing the __default__ attribute directly, but the method object can be passed to [annotationlib.call_evaluate_function()](https://docs.python.org/3/library/annotationlib.html#annotationlib.call_evaluate_function) to evaluate the value in a different format.

Added in version 3.14.     has_default()

Return whether or not the type variable has a default value. This is equivalent to checking whether __default__ is not the typing.NoDefault singleton, except that it does not force evaluation of the [lazily evaluated](https://docs.python.org/3/reference/executionmodel.html#lazy-evaluation) default value.

Added in version 3.13.

Changed in version 3.12: Type variables can now be declared using the [type parameter](https://docs.python.org/3/reference/compound_stmts.html#type-params) syntax introduced by [PEP 695](https://peps.python.org/pep-0695/). The infer_variance parameter was added.

Changed in version 3.13: Support for default values was added.     class typing.TypeVarTuple(name, *, bound=None, covariant=False, contravariant=False, infer_variance=False, default=typing.NoDefault)

Type variable tuple. A specialized form of type variable that enables variadic generics.

Type variable tuples can be declared in [type parameter lists](https://docs.python.org/3/reference/compound_stmts.html#type-params) using a single asterisk (*) before the name:

```
def move_first_element_to_last[T, *Ts](tup: tuple[T, *Ts]) -> tuple[*Ts, T]:
    return (*tup[1:], tup[0])

```

Or by explicitly invoking the TypeVarTuple constructor:

```
T = TypeVar("T")
Ts = TypeVarTuple("Ts")

def move_first_element_to_last(tup: tuple[T, *Ts]) -> tuple[*Ts, T]:
    return (*tup[1:], tup[0])

```

## Special typing primitives (cont. 21)

A normal type variable enables parameterization with a single type. A type variable tuple, in contrast, allows parameterization with an arbitrary number of types by acting like an arbitrary number of type variables wrapped in a tuple. For example:

```
# T is bound to int, Ts is bound to ()
# Return value is (1,), which has type tuple[int]
move_first_element_to_last(tup=(1,))

# T is bound to int, Ts is bound to (str,)
# Return value is ('spam', 1), which has type tuple[str, int]
move_first_element_to_last(tup=(1, 'spam'))

# T is bound to int, Ts is bound to (str, float)
# Return value is ('spam', 3.0, 1), which has type tuple[str, float, int]
move_first_element_to_last(tup=(1, 'spam', 3.0))

# This fails to type check (and fails at runtime)
# because tuple[()] is not compatible with tuple[T, *Ts]
# (at least one element is required)
move_first_element_to_last(tup=())

```

Note the use of the unpacking operator * in tuple[T, *Ts]. Conceptually, you can think of Ts as a tuple of type variables (T1, T2, ...). tuple[T, *Ts] would then become tuple[T, *(T1, T2, ...)], which is equivalent to tuple[T, T1, T2, ...]. (Note that in older versions of Python, you might see this written using Unpack instead, as Unpack[Ts].)

Type variable tuples must always be unpacked. This helps distinguish type variable tuples from normal type variables:

```
x: Ts          # Not valid
x: tuple[Ts]   # Not valid
x: tuple[*Ts]  # The correct way to do it

```

Type variable tuples can be used in the same contexts as normal type variables. For example, in class definitions, arguments, and return types:

```
class Array[*Shape]:
    def __getitem__(self, key: tuple[*Shape]) -> float: ...
    def __abs__(self) -> "Array[*Shape]": ...
    def get_shape(self) -> tuple[*Shape]: ...

```

Type variable tuples can be happily combined with normal type variables:
