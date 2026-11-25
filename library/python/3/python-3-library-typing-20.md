---
title: "typing — Support for type hints: Special typing primitives (cont. 22)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/typing.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use typing — Support for type hints: Special typing primitives (cont. 22)."
relates_to:
  - by-subject/python/3/python-3-library-typing.md
  - by-subject/python/3/python-3-library-typing-19.md
  - by-subject/python/3/python-3-library-typing-21.md
---

# typing — Support for type hints

> Source: https://docs.python.org/3/library/typing.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use typing — Support for type hints: Special typing primitives (cont. 22).

## Special typing primitives (cont. 22)

```
class Array[DType, *Shape]:  # This is fine
    pass

class Array2[*Shape, DType]:  # This would also be fine
    pass

class Height: ...
class Width: ...

float_array_1d: Array[float, Height] = Array()     # Totally fine
int_array_2d: Array[int, Height, Width] = Array()  # Yup, fine too

```

However, note that at most one type variable tuple may appear in a single list of type arguments or type parameters:

```
x: tuple[*Ts, *Ts]            # Not valid
class Array[*Shape, *Shape]:  # Not valid
    pass

```

Finally, an unpacked type variable tuple can be used as the type annotation of *args:

```
def call_soon[*Ts](
    callback: Callable[[*Ts], None],
    *args: *Ts
) -> None:
    ...
    callback(*args)

```

In contrast to non-unpacked annotations of *args - e.g. *args: int, which would specify that all arguments are int - *args: *Ts enables reference to the types of the individual arguments in *args. Here, this allows us to ensure the types of the *args passed to call_soon match the types of the (positional) arguments of callback.

See [PEP 646](https://peps.python.org/pep-0646/) for more details on type variable tuples.   __name__

The name of the type variable tuple.    __covariant__

Whether the type variable tuple has been explicitly marked as covariant.

Added in version 3.15.     __contravariant__

Whether the type variable tuple has been explicitly marked as contravariant.

Added in version 3.15.     __infer_variance__

Whether the type variable tuple’s variance should be inferred by type checkers.

Added in version 3.15.     __default__

The default value of the type variable tuple, or typing.NoDefault if it has no default.

Added in version 3.13.     evaluate_default()

## Special typing primitives (cont. 23)

An [evaluate function](https://docs.python.org/3/glossary.html#term-evaluate-function) corresponding to the __default__ attribute. When called directly, this method supports only the [VALUE](https://docs.python.org/3/library/annotationlib.html#annotationlib.Format.VALUE) format, which is equivalent to accessing the __default__ attribute directly, but the method object can be passed to [annotationlib.call_evaluate_function()](https://docs.python.org/3/library/annotationlib.html#annotationlib.call_evaluate_function) to evaluate the value in a different format.

Added in version 3.14.     has_default()

Return whether or not the type variable tuple has a default value. This is equivalent to checking whether __default__ is not the typing.NoDefault singleton, except that it does not force evaluation of the [lazily evaluated](https://docs.python.org/3/reference/executionmodel.html#lazy-evaluation) default value.

Added in version 3.13.

Type variable tuples created with covariant=True or contravariant=True can be used to declare covariant or contravariant generic types. The bound argument is also accepted, similar to TypeVar, but its actual semantics are yet to be decided.

Added in version 3.11.

Changed in version 3.12: Type variable tuples can now be declared using the [type parameter](https://docs.python.org/3/reference/compound_stmts.html#type-params) syntax introduced by [PEP 695](https://peps.python.org/pep-0695/).

Changed in version 3.13: Support for default values was added.

Changed in version 3.15: Added support for the bound, covariant, contravariant, and infer_variance parameters.     class typing.ParamSpec(name, *, bound=None, covariant=False, contravariant=False, infer_variance=False, default=typing.NoDefault)

Parameter specification variable. A specialized version of type variables.

In [type parameter lists](https://docs.python.org/3/reference/compound_stmts.html#type-params), parameter specifications can be declared with two asterisks (**):

```
type IntFunc[**P] = Callable[P, int]

```
