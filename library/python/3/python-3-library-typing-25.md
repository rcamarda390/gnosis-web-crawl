---
title: "typing — Support for type hints: Special typing primitives (cont. 32)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/typing.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use typing — Support for type hints: Special typing primitives (cont. 32)."
relates_to:
  - by-subject/python/3/python-3-library-typing.md
  - by-subject/python/3/python-3-library-typing-24.md
  - by-subject/python/3/python-3-library-typing-26.md
---

# typing — Support for type hints

> Source: https://docs.python.org/3/library/typing.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use typing — Support for type hints: Special typing primitives (cont. 32).

## Special typing primitives (cont. 32)

runtime_checkable will check only the presence of the required methods or attributes, not their type signatures or types. For example, [ssl.SSLObject](https://docs.python.org/3/library/ssl.html#ssl.SSLObject) is a class, therefore it passes an [issubclass()](https://docs.python.org/3/builtins/functions.html#issubclass) check against Callable. However, the ssl.SSLObject.__init__ method exists only to raise a [TypeError](https://docs.python.org/3/builtins/exceptions.html#TypeError) with a more informative message, therefore making it impossible to call (instantiate) ssl.SSLObject.

Note

An [isinstance()](https://docs.python.org/3/builtins/functions.html#isinstance) check against a runtime-checkable protocol can be surprisingly slow compared to an isinstance() check against a non-protocol class. Consider using alternative idioms such as [hasattr()](https://docs.python.org/3/builtins/functions.html#hasattr) calls for structural checks in performance-sensitive code.

Added in version 3.8.

Changed in version 3.12: The internal implementation of [isinstance()](https://docs.python.org/3/builtins/functions.html#isinstance) checks against runtime-checkable protocols now uses [inspect.getattr_static()](https://docs.python.org/3/library/inspect.html#inspect.getattr_static) to look up attributes (previously, [hasattr()](https://docs.python.org/3/builtins/functions.html#hasattr) was used). As a result, some objects which used to be considered instances of a runtime-checkable protocol may no longer be considered instances of that protocol on Python 3.12+, and vice versa. Most users are unlikely to be affected by this change.

Changed in version 3.12: The members of a runtime-checkable protocol are now considered “frozen” at runtime as soon as the class has been created. Monkey-patching attributes onto a runtime-checkable protocol will still work, but will have no impact on [isinstance()](https://docs.python.org/3/builtins/functions.html#isinstance) checks comparing objects to the protocol. See [What’s new in Python 3.12](https://docs.python.org/3/whatsnew/3.12.html#whatsnew-typing-py312) for more details.

## Special typing primitives (cont. 33)

Deprecated since version 3.15, will be removed in version 3.20: It is deprecated to call [isinstance()](https://docs.python.org/3/builtins/functions.html#isinstance) and [issubclass()](https://docs.python.org/3/builtins/functions.html#issubclass) checks on protocol classes that were not explicitly decorated with runtime_checkable() but that inherit from a runtime-checkable protocol class. This will throw a [TypeError](https://docs.python.org/3/builtins/exceptions.html#TypeError) in Python 3.20.     class typing.TypedDict(dict)

Special construct to add type hints to a dictionary. At runtime “TypedDict instances” are simply [dicts](https://docs.python.org/3/builtins/stdtypes.html#dict).

TypedDict declares a dictionary type that expects all of its instances to have a certain set of keys, where each key is associated with a value of a consistent type. This expectation is not checked at runtime but is only enforced by type checkers. Usage:

```
class Point2D(TypedDict):
    x: int
    y: int
    label: str

a: Point2D = {'x': 1, 'y': 2, 'label': 'good'}  # OK
b: Point2D = {'z': 3, 'label': 'bad'}           # Fails type check

assert Point2D(x=1, y=2, label='first') == dict(x=1, y=2, label='first')

```

An alternative way to create a TypedDict is by using function-call syntax. The second argument must be a literal [dict](https://docs.python.org/3/builtins/stdtypes.html#dict):

```
Point2D = TypedDict('Point2D', {'x': int, 'y': int, 'label': str})

```

This functional syntax allows defining keys which are not valid [identifiers](https://docs.python.org/3/reference/lexical_analysis.html#identifiers), for example because they are keywords or contain hyphens, or when key names must not be [mangled](https://docs.python.org/3/reference/expressions.html#private-name-mangling) like regular private names:
