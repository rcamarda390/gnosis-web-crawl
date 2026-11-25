---
title: "dataclasses — Data Classes: Module contents   @dataclasses.dataclass(*, init=True, repr=True, eq=True, order=False, unsa"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/dataclasses.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use dataclasses — Data Classes: Module contents   @dataclasses.dataclass(*, init=True, repr=True, eq=True, order=False, unsa."
relates_to:
  - by-subject/python/3/python-3-library-dataclasses.md
  - by-subject/python/3/python-3-library-dataclasses-2.md
  - by-subject/python/3/python-3-library-dataclasses-4.md
---

# dataclasses — Data Classes

> Source: https://docs.python.org/3/library/dataclasses.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use dataclasses — Data Classes: Module contents   @dataclasses.dataclass(*, init=True, repr=True, eq=True, order=False, unsa.

## Module contents   @dataclasses.dataclass(*, init=True, repr=True, eq=True, order=False, unsafe_hash=False, frozen=False, match_args=True, kw_only=False, slots=False, weakref_slot=False) (cont. 3)

If eq and frozen are both true, by default @dataclass will generate a __hash__() method for you. If eq is true and frozen is false, __hash__() will be set to None, marking it unhashable (which it is, since it is mutable). If eq is false, __hash__() will be left untouched meaning the __hash__() method of the superclass will be used (if the superclass is [object](https://docs.python.org/3/builtins/functions.html#object), this means it will fall back to id-based hashing).
- frozen: If true (the default is False), assigning to fields will generate an exception. This emulates read-only frozen instances. See the discussion below.

If [__setattr__()](https://docs.python.org/3/reference/datamodel.html#object.__setattr__) or [__delattr__()](https://docs.python.org/3/reference/datamodel.html#object.__delattr__) is defined in the class and frozen is true, then [TypeError](https://docs.python.org/3/builtins/exceptions.html#TypeError) is raised.
- match_args: If true (the default is True), the [__match_args__](https://docs.python.org/3/reference/datamodel.html#object.__match_args__) tuple will be created from the list of non keyword-only parameters to the generated [__init__()](https://docs.python.org/3/reference/datamodel.html#object.__init__) method (even if __init__() is not generated, see above). If false, or if __match_args__ is already defined in the class, then __match_args__ will not be generated.

Added in version 3.10.
- kw_only: If true (the default value is False), then all fields will be marked as keyword-only. If a field is marked as keyword-only, then the only effect is that the [__init__()](https://docs.python.org/3/reference/datamodel.html#object.__init__) parameter generated from a keyword-only field must be specified with a keyword when __init__() is called. See the [parameter](https://docs.python.org/3/glossary.html#term-parameter) glossary entry for details. Also see the KW_ONLY section.

Keyword-only fields are not included in __match_args__.

## Module contents   @dataclasses.dataclass(*, init=True, repr=True, eq=True, order=False, unsafe_hash=False, frozen=False, match_args=True, kw_only=False, slots=False, weakref_slot=False) (cont. 4)

Added in version 3.10.
- slots: If true (the default is False), [__slots__](https://docs.python.org/3/reference/datamodel.html#object.__slots__) attribute will be generated and new class will be returned instead of the original one. If __slots__ is already defined in the class, then [TypeError](https://docs.python.org/3/builtins/exceptions.html#TypeError) is raised.

Warning

Passing parameters to a base class [__init_subclass__()](https://docs.python.org/3/reference/datamodel.html#object.__init_subclass__) when using slots=True will result in a [TypeError](https://docs.python.org/3/builtins/exceptions.html#TypeError). Either use __init_subclass__ with no parameters or use default values as a workaround. See [gh-91126](https://github.com/python/cpython/issues/91126) for full details.

Added in version 3.10.

Changed in version 3.11: If a field name is already included in the __slots__ of a base class, it will not be included in the generated __slots__ to prevent [overriding them](https://docs.python.org/3/reference/datamodel.html#datamodel-note-slots). Therefore, do not use __slots__ to retrieve the field names of a dataclass. Use fields() instead. To be able to determine inherited slots, base class __slots__ may be any iterable, but not an iterator.
- weakref_slot: If true (the default is False), add a slot named “__weakref__”, which is required to make an instance [weakref-able](https://docs.python.org/3/library/weakref.html#weakref.ref). It is an error to specify weakref_slot=True without also specifying slots=True.

Added in version 3.11.

fields may optionally specify a default value, using normal Python syntax:

```
@dataclass
class C:
    a: int       # 'a' has no default value
    b: int = 0   # assign a default value for 'b'

```

In this example, both a and b will be included in the added [__init__()](https://docs.python.org/3/reference/datamodel.html#object.__init__) method, which will be defined as:

```
def __init__(self, a: int, b: int = 0):

```
