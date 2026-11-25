---
title: "typing — Support for type hints: Special typing primitives (cont. 6)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/typing.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use typing — Support for type hints: Special typing primitives (cont. 6)."
relates_to:
  - by-subject/python/3/python-3-library-typing.md
  - by-subject/python/3/python-3-library-typing-11.md
  - by-subject/python/3/python-3-library-typing-13.md
---

# typing — Support for type hints

> Source: https://docs.python.org/3/library/typing.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use typing — Support for type hints: Special typing primitives (cont. 6).

## Special typing primitives (cont. 6)

```
from collections.abc import Callable
from threading import Lock
from typing import Concatenate

# Use this lock to ensure that only one thread is executing a function
# at any time.
my_lock = Lock()

def with_lock[**P, R](f: Callable[Concatenate[Lock, P], R]) -> Callable[P, R]:
    '''A type-safe decorator which provides a lock.'''
    def inner(*args: P.args, **kwargs: P.kwargs) -> R:
        # Provide the lock as the first argument.
        return f(my_lock, *args, **kwargs)
    return inner

@with_lock
def sum_threadsafe(lock: Lock, numbers: list[float]) -> float:
    '''Add a list of numbers together in a thread-safe manner.'''
    with lock:
        return sum(numbers)

# We don't need to pass in the lock ourselves thanks to the decorator.
sum_threadsafe([1.1, 2.2, 3.3])

```

Added in version 3.10.

See also
- [PEP 612](https://peps.python.org/pep-0612/) – Parameter Specification Variables (the PEP which introduced ParamSpec and Concatenate)
- ParamSpec
- Annotating callable objects      typing.Literal

Special typing form to define “literal types”.

Literal can be used to indicate to type checkers that the annotated object has a value equivalent to one of the provided literals.

For example:

```
def validate_simple(data: Any) -> Literal[True]:  # always returns True
    ...

type Mode = Literal['r', 'rb', 'w', 'wb']
def open_helper(file: str, mode: Mode) -> str:
    ...

open_helper('/some/path', 'r')      # Passes type check
open_helper('/other/path', 'typo')  # Error in type checker

```

Literal[...] cannot be subclassed. At runtime, an arbitrary value is allowed as type argument to Literal[...], but type checkers may impose restrictions. See [PEP 586](https://peps.python.org/pep-0586/) for more details about literal types.

Additional details:
- The arguments must be literal values and there must be at least one.
- Nested Literal types are flattened, e.g.:

## Special typing primitives (cont. 7)

```
assert Literal[Literal[1, 2], 3] == Literal[1, 2, 3]

```

However, this does not apply to Literal types referenced through a type alias, to avoid forcing evaluation of the underlying TypeAliasType:

```
type A = Literal[1, 2]
assert Literal[A, 3] != Literal[1, 2, 3]

```

- Redundant arguments are skipped, e.g.:

```
assert Literal[1, 2, 1] == Literal[1, 2]

```

- When comparing literals, the argument order is ignored, e.g.:

```
assert Literal[1, 2] == Literal[2, 1]

```

- You cannot subclass or instantiate a Literal.
- You cannot write Literal[X][Y].

Added in version 3.8.

Changed in version 3.9.1: Literal now de-duplicates parameters. Equality comparisons of Literal objects are no longer order dependent. Literal objects will now raise a [TypeError](https://docs.python.org/3/builtins/exceptions.html#TypeError) exception during equality comparisons if one of their parameters are not [hashable](https://docs.python.org/3/glossary.html#term-hashable).     typing.ClassVar

Special type construct to mark class variables.

As introduced in [PEP 526](https://peps.python.org/pep-0526/), a variable annotation wrapped in ClassVar indicates that a given attribute is intended to be used as a class variable and should not be set on instances of that class. Usage:

```
class Starship:
    stats: ClassVar[dict[str, int]] = {} # class variable
    damage: int = 10                     # instance variable

```

ClassVar accepts only types and cannot be further subscribed.

ClassVar is not a class itself, and cannot be used with [isinstance()](https://docs.python.org/3/builtins/functions.html#isinstance) or [issubclass()](https://docs.python.org/3/builtins/functions.html#issubclass). ClassVar does not change Python runtime behavior, but it can be used by static type checkers. For example, a type checker might flag the following code as an error:

```
enterprise_d = Starship(3000)
enterprise_d.stats = {} # Error, setting class variable on instance
Starship.stats = {}     # This is OK

```

Added in version 3.5.3.
