---
title: "enum — Support for enumerations"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/enum.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use enum — Support for enumerations."
relates_to:
  - by-subject/python/3/python-3-library-enum-2.md
---

# enum — Support for enumerations

> Source: https://docs.python.org/3/library/enum.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use enum — Support for enumerations.

Added in version 3.4.

Source code: [Lib/enum.py](https://github.com/python/cpython/tree/3.15/Lib/enum.py)

Important

This page contains the API reference information. For tutorial information and discussion of more advanced topics, see
- [Basic Tutorial](https://docs.python.org/3/howto/enum.html#enum-basic-tutorial)
- [Advanced Tutorial](https://docs.python.org/3/howto/enum.html#enum-advanced-tutorial)
- [Enum Cookbook](https://docs.python.org/3/howto/enum.html#enum-cookbook)

An enumeration:
- is a set of symbolic names (members) bound to unique values
- can be iterated over to return its canonical (i.e. non-alias) members in definition order
- uses call syntax to return members by value
- uses index syntax to return members by name

Enumerations are created either by using [class](https://docs.python.org/3/reference/compound_stmts.html#class) syntax, or by using function-call syntax:

```
>>> from enum import Enum

>>> # class syntax
>>> class Color(Enum):
...     RED = 1
...     GREEN = 2
...     BLUE = 3

>>> # functional syntax
>>> Color = Enum('Color', [('RED', 1), ('GREEN', 2), ('BLUE', 3)])

```

Even though we can use [class](https://docs.python.org/3/reference/compound_stmts.html#class) syntax to create Enums, Enums are not normal Python classes. See [How are Enums different?](https://docs.python.org/3/howto/enum.html#enum-class-differences) for more details.

Note

Nomenclature
- The class Color is an enumeration (or enum)
- The attributes Color.RED, Color.GREEN, etc., are enumeration members (or members) and are functionally constants.
- The enum members have names and values (the name of Color.RED is RED, the value of Color.BLUE is 3, etc.)

## Module contents

EnumType

The type for Enum and its subclasses.

Enum

Base class for creating enumerated constants.

IntEnum

Base class for creating enumerated constants that are also subclasses of [int](https://docs.python.org/3/builtins/functions.html#int). (Notes)

StrEnum

Base class for creating enumerated constants that are also subclasses of [str](https://docs.python.org/3/builtins/stdtypes.html#str). (Notes)

Flag

Base class for creating enumerated constants that can be combined using the bitwise operations without losing their Flag membership.

IntFlag

Base class for creating enumerated constants that can be combined using the bitwise operators without losing their IntFlag membership. IntFlag members are also subclasses of [int](https://docs.python.org/3/builtins/functions.html#int). (Notes)

ReprEnum

Used by IntEnum, StrEnum, and IntFlag to keep the [str()](https://docs.python.org/3/builtins/stdtypes.html#str) of the mixed-in type.

EnumCheck

An enumeration with the values CONTINUOUS, NAMED_FLAGS, and UNIQUE, for use with verify() to ensure various constraints are met by a given enumeration.

FlagBoundary

An enumeration with the values STRICT, CONFORM, EJECT, and KEEP which allows for more fine-grained control over how invalid values are dealt with in an enumeration.

EnumDict

A subclass of [dict](https://docs.python.org/3/builtins/stdtypes.html#dict) for use when subclassing EnumType.

auto

Instances are replaced with an appropriate value for Enum members. StrEnum defaults to the lower-cased version of the member name, while other Enums default to 1 and increase from there.

@property
