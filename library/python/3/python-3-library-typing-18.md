---
title: "typing — Support for type hints: Special typing primitives (cont. 18)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/typing.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use typing — Support for type hints: Special typing primitives (cont. 18)."
relates_to:
  - by-subject/python/3/python-3-library-typing.md
  - by-subject/python/3/python-3-library-typing-17.md
  - by-subject/python/3/python-3-library-typing-19.md
---

# typing — Support for type hints

> Source: https://docs.python.org/3/library/typing.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use typing — Support for type hints: Special typing primitives (cont. 18).

## Special typing primitives (cont. 18)

```
# Can be anything with an __abs__ method
def print_abs[T: SupportsAbs](arg: T) -> None:
    print("Absolute value:", abs(arg))

U = TypeVar('U', bound=str|bytes)  # Can be any subtype of the union str|bytes
V = TypeVar('V', bound=SupportsAbs)  # Can be anything with an __abs__ method

```

Using a constrained type variable, however, means that the TypeVar can only ever be solved as being exactly one of the constraints given:

```
a = concatenate('one', 'two')
reveal_type(a)  # revealed type is str

b = concatenate(StringSubclass('one'), StringSubclass('two'))
reveal_type(b)  # revealed type is str, despite StringSubclass being passed in

c = concatenate('one', b'two')  # error: type variable 'A' can be either str or bytes in a function call, but not both

```

At runtime, isinstance(x, T) will raise [TypeError](https://docs.python.org/3/builtins/exceptions.html#TypeError).   __name__

The name of the type variable.    __covariant__

Whether the type var has been explicitly marked as covariant.    __contravariant__

Whether the type var has been explicitly marked as contravariant.    __infer_variance__

Whether the type variable’s variance should be inferred by type checkers.

Added in version 3.12.     __bound__

The upper bound of the type variable, if any.

Changed in version 3.12: For type variables created through [type parameter syntax](https://docs.python.org/3/reference/compound_stmts.html#type-params), the bound is evaluated only when the attribute is accessed, not when the type variable is created (see [Lazy evaluation](https://docs.python.org/3/reference/executionmodel.html#lazy-evaluation)).     evaluate_bound()

## Special typing primitives (cont. 19)

An [evaluate function](https://docs.python.org/3/glossary.html#term-evaluate-function) corresponding to the __bound__ attribute. When called directly, this method supports only the [VALUE](https://docs.python.org/3/library/annotationlib.html#annotationlib.Format.VALUE) format, which is equivalent to accessing the __bound__ attribute directly, but the method object can be passed to [annotationlib.call_evaluate_function()](https://docs.python.org/3/library/annotationlib.html#annotationlib.call_evaluate_function) to evaluate the value in a different format.

Added in version 3.14.     __constraints__

A tuple containing the constraints of the type variable, if any.

Changed in version 3.12: For type variables created through [type parameter syntax](https://docs.python.org/3/reference/compound_stmts.html#type-params), the constraints are evaluated only when the attribute is accessed, not when the type variable is created (see [Lazy evaluation](https://docs.python.org/3/reference/executionmodel.html#lazy-evaluation)).     evaluate_constraints()

An [evaluate function](https://docs.python.org/3/glossary.html#term-evaluate-function) corresponding to the __constraints__ attribute. When called directly, this method supports only the [VALUE](https://docs.python.org/3/library/annotationlib.html#annotationlib.Format.VALUE) format, which is equivalent to accessing the __constraints__ attribute directly, but the method object can be passed to [annotationlib.call_evaluate_function()](https://docs.python.org/3/library/annotationlib.html#annotationlib.call_evaluate_function) to evaluate the value in a different format.

Added in version 3.14.     __default__

The default value of the type variable, or typing.NoDefault if it has no default.

Added in version 3.13.     evaluate_default()
