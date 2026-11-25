---
title: "typing — Support for type hints: Special typing primitives (cont. 28)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/typing.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use typing — Support for type hints: Special typing primitives (cont. 28)."
relates_to:
  - by-subject/python/3/python-3-library-typing.md
  - by-subject/python/3/python-3-library-typing-22.md
  - by-subject/python/3/python-3-library-typing-24.md
---

# typing — Support for type hints

> Source: https://docs.python.org/3/library/typing.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use typing — Support for type hints: Special typing primitives (cont. 28).

## Special typing primitives (cont. 28)

An [evaluate function](https://docs.python.org/3/glossary.html#term-evaluate-function) corresponding to the __value__ attribute. When called directly, this method supports only the [VALUE](https://docs.python.org/3/library/annotationlib.html#annotationlib.Format.VALUE) format, which is equivalent to accessing the __value__ attribute directly, but the method object can be passed to [annotationlib.call_evaluate_function()](https://docs.python.org/3/library/annotationlib.html#annotationlib.call_evaluate_function) to evaluate the value in a different format:

```
>>> type Alias = undefined
>>> Alias.__value__
Traceback (most recent call last):
...
NameError: name 'undefined' is not defined
>>> from annotationlib import Format, call_evaluate_function
>>> Alias.evaluate_value(Format.VALUE)
Traceback (most recent call last):
...
NameError: name 'undefined' is not defined
>>> call_evaluate_function(Alias.evaluate_value, Format.FORWARDREF)
ForwardRef('undefined')

```

Added in version 3.14.

Unpacking

Type aliases support star unpacking using the *Alias syntax. This is equivalent to using Unpack[Alias] directly:

```
>>> type Alias = tuple[int, str]
>>> type Unpacked = tuple[bool, *Alias]
>>> Unpacked.__value__
tuple[bool, typing.Unpack[Alias]]

```

Added in version 3.14.

#### Other special directives

These functions and classes should not be used directly as annotations. Their intended purpose is to be building blocks for creating and declaring types.   class typing.NamedTuple

Typed version of [collections.namedtuple()](by-subject/python/3/python-3-library-collections.md).

Usage:

```
class Employee(NamedTuple):
    name: str
    id: int

```

This is equivalent to:

```
Employee = collections.namedtuple('Employee', ['name', 'id'])

```

To give a field a default value, you can assign to it in the class body:

```
class Employee(NamedTuple):
    name: str
    id: int = 3

employee = Employee('Guido')
assert employee.id == 3

```

Fields with a default value must come after any fields without a default.

## Special typing primitives (cont. 29)

The types for each field name can be retrieved by calling [annotationlib.get_annotations()](https://docs.python.org/3/library/annotationlib.html#annotationlib.get_annotations) on the resulting class. (The field names are in the _fields attribute and the default values are in the _field_defaults attribute, both of which are part of the [namedtuple()](by-subject/python/3/python-3-library-collections.md) API.)

NamedTuple subclasses can also have docstrings and methods:

```
class Employee(NamedTuple):
    """Represents an employee."""
    name: str
    id: int = 3

    def __repr__(self) -> str:
        return f'<Employee {self.name}, id={self.id}>'

```

NamedTuple subclasses can be generic:

```
class Group[T](NamedTuple):
    key: T
    group: list[T]

```

Backward-compatible usage:

```
# For creating a generic NamedTuple on Python 3.11
T = TypeVar("T")

class Group(NamedTuple, Generic[T]):
    key: T
    group: list[T]

# A functional syntax is also supported
Employee = NamedTuple('Employee', [('name', str), ('id', int)])

```

Changed in version 3.6: Added support for [PEP 526](https://peps.python.org/pep-0526/) variable annotation syntax.

Changed in version 3.6.1: Added support for default values, methods, and docstrings.

Changed in version 3.8: The _field_types and __annotations__ attributes are now regular dictionaries instead of instances of OrderedDict.

Changed in version 3.9: Removed the _field_types attribute in favor of the more standard __annotations__ attribute which has the same information.

Changed in version 3.9: NamedTuple is now a function rather than a class. It can still be used as a class base, as described above.

Changed in version 3.11: Added support for generic namedtuples.

Changed in version 3.14: Using [super()](https://docs.python.org/3/builtins/functions.html#super) (and the __class__ [closure variable](https://docs.python.org/3/glossary.html#term-closure-variable)) in methods of NamedTuple subclasses is unsupported and causes a [TypeError](https://docs.python.org/3/builtins/exceptions.html#TypeError).     class typing.NewType(name, tp)
