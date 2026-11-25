---
title: "typing — Support for type hints: The Any type"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/typing.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use typing — Support for type hints: The Any type."
relates_to:
  - by-subject/python/3/python-3-library-typing.md
  - by-subject/python/3/python-3-library-typing-7.md
  - by-subject/python/3/python-3-library-typing-9.md
---

# typing — Support for type hints

> Source: https://docs.python.org/3/library/typing.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use typing — Support for type hints: The Any type.

## The Any type

A special kind of type is Any. A static type checker will treat every type as assignable to Any and Any as assignable to every type.

This means that it is possible to perform any operation or method call on a value of type Any and assign it to any variable:

```
from typing import Any

a: Any = None
a = []          # OK
a = 2           # OK

s: str = ''
s = a           # OK

def foo(item: Any) -> int:
    # Passes type checking; 'item' could be any type,
    # and that type might have a 'bar' method
    item.bar()
    ...

```

Notice that no type checking is performed when assigning a value of type Any to a more precise type. For example, the static type checker did not report an error when assigning a to s even though s was declared to be of type [str](https://docs.python.org/3/builtins/stdtypes.html#str) and receives an [int](https://docs.python.org/3/builtins/functions.html#int) value at runtime!

Furthermore, all functions without a return type or parameter types will implicitly default to using Any:

```
def legacy_parser(text):
    ...
    return data

# A static type checker will treat the above
# as having the same signature as:
def legacy_parser(text: Any) -> Any:
    ...
    return data

```

This behavior allows Any to be used as an escape hatch when you need to mix dynamically and statically typed code.

Contrast the behavior of Any with the behavior of [object](https://docs.python.org/3/builtins/functions.html#object). Similar to Any, every type is a subtype of object. However, unlike Any, the reverse is not true: object is not a subtype of every other type.

That means when the type of a value is [object](https://docs.python.org/3/builtins/functions.html#object), a type checker will reject almost all operations on it, and assigning it to a variable (or using it as a return value) of a more specialized type is a type error. For example:

## The Any type (cont. 1)

```
def hash_a(item: object) -> int:
    # Fails type checking; an object does not have a 'magic' method.
    item.magic()
    ...

def hash_b(item: Any) -> int:
    # Passes type checking
    item.magic()
    ...

# Passes type checking, since ints and strs are subclasses of object
hash_a(42)
hash_a("foo")

# Passes type checking, since Any is assignable to all types
hash_b(42)
hash_b("foo")

```

Use [object](https://docs.python.org/3/builtins/functions.html#object) to indicate that a value could be any type in a typesafe manner. Use Any to indicate that a value is dynamically typed.

## Nominal vs structural subtyping

Initially [PEP 484](https://peps.python.org/pep-0484/) defined the Python static type system as using nominal subtyping. This means that a class A is allowed where a class B is expected if and only if A is a subclass of B.

This requirement previously also applied to abstract base classes, such as [Iterable](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable). The problem with this approach is that a class had to be explicitly marked to support them, which is unpythonic and unlike what one would normally do in idiomatic dynamically typed Python code. For example, this conforms to [PEP 484](https://peps.python.org/pep-0484/):

```
from collections.abc import Sized, Iterable, Iterator

class Bucket(Sized, Iterable[int]):
    ...
    def __len__(self) -> int: ...
    def __iter__(self) -> Iterator[int]: ...

```

[PEP 544](https://peps.python.org/pep-0544/) solves this problem by allowing users to write the above code without explicit base classes in the class definition, allowing Bucket to be implicitly considered a subtype of both Sized and Iterable[int] by static type checkers. This is known as structural subtyping (or static duck-typing):

```
from collections.abc import Iterator, Iterable

class Bucket:  # Note: no base classes
    ...
    def __len__(self) -> int: ...
    def __iter__(self) -> Iterator[int]: ...

def collect(items: Iterable[int]) -> int: ...
result = collect(Bucket())  # Passes type check

```

Moreover, by subclassing a special class Protocol, a user can define new custom protocols to fully enjoy structural subtyping (see examples below).
