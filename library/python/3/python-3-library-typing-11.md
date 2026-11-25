---
title: "typing — Support for type hints: Special typing primitives (cont. 4)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/typing.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use typing — Support for type hints: Special typing primitives (cont. 4)."
relates_to:
  - by-subject/python/3/python-3-library-typing.md
  - by-subject/python/3/python-3-library-typing-10.md
  - by-subject/python/3/python-3-library-typing-12.md
---

# typing — Support for type hints

> Source: https://docs.python.org/3/library/typing.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use typing — Support for type hints: Special typing primitives (cont. 4).

## Special typing primitives (cont. 4)

To define a union, use e.g. Union[int, str] or the shorthand int | str. Using that shorthand is recommended. Details:
- The arguments must be types and there must be at least one.
- Unions of unions are flattened, e.g.:

```
Union[Union[int, str], float] == Union[int, str, float]

```

However, this does not apply to unions referenced through a type alias, to avoid forcing evaluation of the underlying TypeAliasType:

```
type A = Union[int, str]
Union[A, float] != Union[int, str, float]

```

- Unions of a single argument vanish, e.g.:

```
Union[int] == int  # The constructor actually returns int

```

- Redundant arguments are skipped, e.g.:

```
Union[int, str, int] == Union[int, str] == int | str

```

- When comparing unions, the argument order is ignored, e.g.:

```
Union[int, str] == Union[str, int]

```

- You cannot subclass or instantiate a Union.
- You cannot write Union[X][Y].

Changed in version 3.7: Don’t remove explicit subclasses from unions at runtime.

Changed in version 3.10: Unions can now be written as X | Y. See [union type expressions](https://docs.python.org/3/builtins/stdtypes.html#types-union).

Changed in version 3.14: [types.UnionType](https://docs.python.org/3/library/types.html#types.UnionType) is now an alias for Union, and both Union[int, str] and int | str create instances of the same class. To check whether an object is a Union at runtime, use isinstance(obj, Union). For compatibility with earlier versions of Python, use get_origin(obj) is typing.Union or get_origin(obj) is types.UnionType.     typing.Optional

Optional[X] is equivalent to X | None (or Union[X, None]).

Note that this is not the same concept as an optional argument, which is one that has a default. An optional argument with a default does not require the Optional qualifier on its type annotation just because it is optional. For example:

```
def foo(arg: int = 0) -> None:
    ...

```

## Special typing primitives (cont. 5)

On the other hand, if an explicit value of None is allowed, the use of Optional is appropriate, whether the argument is optional or not. For example:

```
def foo(arg: Optional[int] = None) -> None:
    ...

```

Changed in version 3.10: Optional can now be written as X | None. See [union type expressions](https://docs.python.org/3/builtins/stdtypes.html#types-union).     typing.Concatenate

Special form for annotating higher-order functions.

Concatenate can be used in conjunction with Callable and ParamSpec to annotate a higher-order callable which adds, removes, or transforms parameters of another callable. Usage is in the form Concatenate[Arg1Type, Arg2Type, ..., ParamSpecVariable]. Concatenate is valid when used in Callable type hints and when instantiating user-defined generic classes with ParamSpec parameters. The last parameter to Concatenate must be a ParamSpec or ellipsis (...).

For example, to annotate a decorator with_lock which provides a [threading.Lock](https://docs.python.org/3/library/threading.html#threading.Lock) to the decorated function, Concatenate can be used to indicate that with_lock expects a callable which takes in a Lock as the first argument, and returns a callable with a different type signature. In this case, the ParamSpec indicates that the returned callable’s parameter types are dependent on the parameter types of the callable being passed in:
