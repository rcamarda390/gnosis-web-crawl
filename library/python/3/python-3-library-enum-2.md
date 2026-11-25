---
title: "enum — Support for enumerations: Module contents (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/enum.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use enum — Support for enumerations: Module contents (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-library-enum.md
  - by-subject/python/3/python-3-library-enum-3.md
---

# enum — Support for enumerations

> Source: https://docs.python.org/3/library/enum.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use enum — Support for enumerations: Module contents (cont. 1).

## Module contents (cont. 1)

Allows Enum members to have attributes without conflicting with member names. The value and name attributes are implemented this way.

@unique

Enum class decorator that ensures only one name is bound to any one value.

@verify

Enum class decorator that checks user-selectable constraints on an enumeration.

@member

Make obj a member. Can be used as a decorator.

@nonmember

Do not make obj a member. Can be used as a decorator.

@global_enum

Modify the [str()](https://docs.python.org/3/builtins/stdtypes.html#str) and [repr()](https://docs.python.org/3/builtins/functions.html#repr) of an enum to show its members as belonging to the module instead of its class, and export the enum members to the global namespace.

show_flag_values()

Return a list of all power-of-two integers contained in a flag.

enum.bin()

Like built-in [bin()](https://docs.python.org/3/builtins/functions.html#bin), except negative values are represented in two’s complement, and the leading bit always indicates sign (0 implies positive, 1 implies negative).

Added in version 3.6: Flag, IntFlag, auto

Added in version 3.11: StrEnum, EnumCheck, ReprEnum, FlagBoundary, property, member, nonmember, global_enum, show_flag_values

Added in version 3.13: EnumDict

## Data types   class enum.EnumType

EnumType is the [metaclass](https://docs.python.org/3/glossary.html#term-metaclass) for enum enumerations. It is possible to subclass EnumType – see [Subclassing EnumType](https://docs.python.org/3/howto/enum.html#enumtype-examples) for details.

EnumType is responsible for setting the correct __repr__(), __str__(), __format__(), and __reduce__() methods on the final enum, as well as creating the enum members, properly handling duplicates, providing iteration over the enum class, etc.

Added in version 3.11: Before 3.11 EnumType was called EnumMeta, which is still available as an alias.    __call__(cls, value, names=None, *, module=None, qualname=None, type=None, start=1, boundary=None)

This method is called in two different ways:
- to look up an existing member:

 cls:

The enum class being called.  value:

The value to lookup.
- to use the cls enum to create a new enum (only if the existing enum does not have any members):

 cls:

The enum class being called.  value:

The name of the new Enum to create.  names:

The names/values of the members for the new Enum.  module:

The name of the module the new Enum is created in.  qualname:

The actual location in the module where this Enum can be found.  type:

A mix-in type for the new Enum.  start:

The first integer value for the Enum (used by auto).  boundary:

How to handle out-of-range values from bit operations (Flag only).         __contains__(cls, member)

Returns True if member belongs to the cls:

```
>>> some_var = Color.RED
>>> some_var in Color
True
>>> Color.RED.value in Color
True

```

Changed in version 3.12: Before Python 3.12, a TypeError is raised if a non-Enum-member is used in a containment check.     __dir__(cls)

Returns ['__class__', '__doc__', '__members__', '__module__'] and the names of the members in cls:

```
>>> dir(Color)
['BLUE', 'GREEN', 'RED', '__class__', '__contains__', '__doc__', '__getitem__', '__init_subclass__', '__iter__', '__len__', '__members__', '__module__', '__name__', '__qualname__']

```
