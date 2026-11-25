---
title: "typing — Support for type hints: Special typing primitives (cont. 30)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/typing.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use typing — Support for type hints: Special typing primitives (cont. 30)."
relates_to:
  - by-subject/python/3/python-3-library-typing.md
  - by-subject/python/3/python-3-library-typing-23.md
  - by-subject/python/3/python-3-library-typing-25.md
---

# typing — Support for type hints

> Source: https://docs.python.org/3/library/typing.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use typing — Support for type hints: Special typing primitives (cont. 30).

## Special typing primitives (cont. 30)

Helper class to create low-overhead distinct types.

A NewType is considered a distinct type by a type checker. At runtime, however, calling a NewType returns its argument unchanged.

Usage:

```
UserId = NewType('UserId', int)  # Declare the NewType "UserId"
first_user = UserId(1)  # "UserId" returns the argument unchanged at runtime

```

    __module__

The name of the module in which the new type is defined.    __name__

The name of the new type.    __supertype__

The type that the new type is based on.

Added in version 3.5.2.

Changed in version 3.10: NewType is now a class rather than a function.     class typing.Protocol(Generic)

Base class for protocol classes.

Protocol classes are defined like this:

```
class Proto(Protocol):
    def meth(self) -> int:
        ...

```

Such classes are primarily used with static type checkers that recognize structural subtyping (static duck-typing), for example:

```
class C:
    def meth(self) -> int:
        return 0

def func(x: Proto) -> int:
    return x.meth()

func(C())  # Passes static type check

```

See [PEP 544](https://peps.python.org/pep-0544/) for more details. Protocol classes decorated with @runtime_checkable (described later) act as simple-minded runtime protocols that check only the presence of given attributes, ignoring their type signatures. Protocol classes without this decorator cannot be used as the second argument to [isinstance()](https://docs.python.org/3/builtins/functions.html#isinstance) or [issubclass()](https://docs.python.org/3/builtins/functions.html#issubclass).

Protocol classes can be generic, for example:

```
class GenProto[T](Protocol):
    def meth(self) -> T:
        ...

```

In code that needs to be compatible with Python 3.11 or older, generic Protocols can be written as follows:

```
T = TypeVar("T")

class GenProto(Protocol[T]):
    def meth(self) -> T:
        ...

```

Added in version 3.8.

## Special typing primitives (cont. 31)

Deprecated since version 3.15, will be removed in version 3.20: It is deprecated to call [isinstance()](https://docs.python.org/3/builtins/functions.html#isinstance) and [issubclass()](https://docs.python.org/3/builtins/functions.html#issubclass) checks on protocol classes that were not explicitly decorated with runtime_checkable() but that inherit from a runtime-checkable protocol class. This will throw a [TypeError](https://docs.python.org/3/builtins/exceptions.html#TypeError) in Python 3.20.     @typing.runtime_checkable

Mark a protocol class as a runtime protocol.

Such a protocol can be used with [isinstance()](https://docs.python.org/3/builtins/functions.html#isinstance) and [issubclass()](https://docs.python.org/3/builtins/functions.html#issubclass). This allows a simple-minded structural check, very similar to “one-trick ponies” in [collections.abc](https://docs.python.org/3/library/collections.abc.html#module-collections.abc) such as [Iterable](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable). For example:

```
@runtime_checkable
class Closable(Protocol):
    def close(self): ...

assert isinstance(open('/some/file'), Closable)

@runtime_checkable
class Named(Protocol):
    name: str

import threading
assert isinstance(threading.Thread(name='Bob'), Named)

```

Runtime checkability of protocols is not inherited. A subclass of a runtime-checkable protocol is only runtime-checkable if it is explicitly marked as such, regardless of class hierarchy:

```
@runtime_checkable
class Iterable(Protocol):
    def __iter__(self): ...

# Without @runtime_checkable, Reversible would no longer be runtime-checkable.
@runtime_checkable
class Reversible(Iterable, Protocol):
    def __reversed__(self): ...

```

This decorator raises [TypeError](https://docs.python.org/3/builtins/exceptions.html#TypeError) when applied to a non-protocol class.

Note
