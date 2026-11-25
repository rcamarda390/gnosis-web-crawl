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
  - by-subject/python/3/python-3-library-dataclasses-3.md
---

# dataclasses — Data Classes

> Source: https://docs.python.org/3/library/dataclasses.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use dataclasses — Data Classes: Module contents   @dataclasses.dataclass(*, init=True, repr=True, eq=True, order=False, unsa.

## Module contents   @dataclasses.dataclass(*, init=True, repr=True, eq=True, order=False, unsafe_hash=False, frozen=False, match_args=True, kw_only=False, slots=False, weakref_slot=False) (cont. 1)

If the class already defines __repr__(), this parameter is ignored.
- eq: If true (the default), an [__eq__()](https://docs.python.org/3/reference/datamodel.html#object.__eq__) method will be generated.

This method compares the class by comparing each field in order. Both instances in the comparison must be of the identical type.

If the class already defines __eq__(), this parameter is ignored.

Changed in version 3.13: The generated __eq__ method now compares each field individually (for example, self.a == other.a and self.b == other.b), rather than comparing tuples of fields as in previous versions.

This change makes the comparison faster but it may alter results in cases where attributes compare equal by identity but not by value (such as float('nan')).

In Python 3.12 and earlier, the comparison was performed by creating tuples of the fields and comparing them (for example, (self.a, self.b) == (other.a, other.b)).
- order: If true (the default is False), [__lt__()](https://docs.python.org/3/reference/datamodel.html#object.__lt__), [__le__()](https://docs.python.org/3/reference/datamodel.html#object.__le__), [__gt__()](https://docs.python.org/3/reference/datamodel.html#object.__gt__), and [__ge__()](https://docs.python.org/3/reference/datamodel.html#object.__ge__) methods will be generated. These compare the class as if it were a tuple of its fields, in order. Both instances in the comparison must be of the identical type. If order is true and eq is false, a [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) is raised.

If the class already defines any of __lt__(), __le__(), __gt__(), or __ge__(), then [TypeError](https://docs.python.org/3/builtins/exceptions.html#TypeError) is raised.
- unsafe_hash: If true, force dataclasses to create a [__hash__()](https://docs.python.org/3/reference/datamodel.html#object.__hash__) method, even though it may not be safe to do so. Otherwise, generate a __hash__() method according to how eq and frozen are set. The default value is False.

## Module contents   @dataclasses.dataclass(*, init=True, repr=True, eq=True, order=False, unsafe_hash=False, frozen=False, match_args=True, kw_only=False, slots=False, weakref_slot=False) (cont. 2)

__hash__() is used by built-in [hash()](https://docs.python.org/3/builtins/functions.html#hash), and when objects are added to hashed collections such as dictionaries and sets. Having a __hash__() implies that instances of the class are immutable. Mutability is a complicated property that depends on the programmer’s intent, the existence and behavior of __eq__(), and the values of the eq and frozen flags in the @dataclass decorator.

By default, @dataclass will not implicitly add a [__hash__()](https://docs.python.org/3/reference/datamodel.html#object.__hash__) method unless it is safe to do so. Neither will it add or change an existing explicitly defined __hash__() method. Setting the class attribute __hash__ = None has a specific meaning to Python, as described in the __hash__() documentation.

If __hash__() is not explicitly defined, or if it is set to None, then @dataclass may add an implicit __hash__() method. Although not recommended, you can force @dataclass to create a __hash__() method with unsafe_hash=True. This might be the case if your class is logically immutable but can still be mutated. This is a specialized use case and should be considered carefully.

Here are the rules governing implicit creation of a __hash__() method. Note that you cannot both have an explicit __hash__() method in your dataclass and set unsafe_hash=True; this will result in a [TypeError](https://docs.python.org/3/builtins/exceptions.html#TypeError).
