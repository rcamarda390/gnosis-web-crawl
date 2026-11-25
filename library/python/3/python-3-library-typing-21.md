---
title: "typing — Support for type hints: Special typing primitives (cont. 24)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/typing.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use typing — Support for type hints: Special typing primitives (cont. 24)."
relates_to:
  - by-subject/python/3/python-3-library-typing.md
  - by-subject/python/3/python-3-library-typing-20.md
  - by-subject/python/3/python-3-library-typing-22.md
---

# typing — Support for type hints

> Source: https://docs.python.org/3/library/typing.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use typing — Support for type hints: Special typing primitives (cont. 24).

## Special typing primitives (cont. 24)

For compatibility with Python 3.11 and earlier, ParamSpec objects can also be created as follows:

```
P = ParamSpec('P')

```

Parameter specification variables exist primarily for the benefit of static type checkers. They are used to forward the parameter types of one callable to another callable – a pattern commonly found in higher order functions and decorators. They are only valid when used in Concatenate, or as the first argument to Callable, or as parameters for user-defined Generics. See Generic for more information on generic types.

For example, to add basic logging to a function, one can create a decorator add_logging to log function calls. The parameter specification variable tells the type checker that the callable passed into the decorator and the new callable returned by it have inter-dependent type parameters:

```
from collections.abc import Callable
import logging

def add_logging[T, **P](f: Callable[P, T]) -> Callable[P, T]:
    '''A type-safe decorator to add logging to a function.'''
    def inner(*args: P.args, **kwargs: P.kwargs) -> T:
        logging.info(f'{f.__name__} was called')
        return f(*args, **kwargs)
    return inner

@add_logging
def add_two(x: float, y: float) -> float:
    '''Add two numbers together.'''
    return x + y

```

Without ParamSpec, the simplest way to annotate this previously was to use a TypeVar with upper bound Callable[..., Any]. However this causes two problems:
1. The type checker can’t type check the inner function because *args and **kwargs have to be typed Any.
1. cast() may be required in the body of the add_logging decorator when returning the inner function, or the static type checker must be told to ignore the return inner.    args    kwargs

## Special typing primitives (cont. 25)

Since ParamSpec captures both positional and keyword parameters, P.args and P.kwargs can be used to split a ParamSpec into its components. P.args represents the tuple of positional parameters in a given call and should only be used to annotate *args. P.kwargs represents the mapping of keyword parameters to their values in a given call, and should be only be used to annotate **kwargs. Both attributes require the annotated parameter to be in scope. At runtime, P.args and P.kwargs are instances respectively of ParamSpecArgs and ParamSpecKwargs.    __name__

The name of the parameter specification.    __covariant__

Whether the parameter specification has been explicitly marked as covariant.    __contravariant__

Whether the parameter specification has been explicitly marked as contravariant.    __infer_variance__

Whether the parameter specification’s variance should be inferred by type checkers.

Added in version 3.12.     __default__

The default value of the parameter specification, or typing.NoDefault if it has no default.

Added in version 3.13.     evaluate_default()

An [evaluate function](https://docs.python.org/3/glossary.html#term-evaluate-function) corresponding to the __default__ attribute. When called directly, this method supports only the [VALUE](https://docs.python.org/3/library/annotationlib.html#annotationlib.Format.VALUE) format, which is equivalent to accessing the __default__ attribute directly, but the method object can be passed to [annotationlib.call_evaluate_function()](https://docs.python.org/3/library/annotationlib.html#annotationlib.call_evaluate_function) to evaluate the value in a different format.

Added in version 3.14.     has_default()
