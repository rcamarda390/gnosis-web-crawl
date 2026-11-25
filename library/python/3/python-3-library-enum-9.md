---
title: "enum — Support for enumerations: Utilities and decorators   class enum.auto (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/enum.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use enum — Support for enumerations: Utilities and decorators   class enum.auto (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-library-enum.md
  - by-subject/python/3/python-3-library-enum-8.md
---

# enum — Support for enumerations

> Source: https://docs.python.org/3/library/enum.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use enum — Support for enumerations: Utilities and decorators   class enum.auto (cont. 1).

## Utilities and decorators   class enum.auto (cont. 1)

A [class](https://docs.python.org/3/reference/compound_stmts.html#class) decorator specifically for enumerations. It searches an enumeration’s __members__, gathering any aliases it finds; if any are found [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) is raised with the details:

```
>>> from enum import Enum, unique
>>> @unique
... class Mistake(Enum):
...     ONE = 1
...     TWO = 2
...     THREE = 3
...     FOUR = 3
...
Traceback (most recent call last):
...
ValueError: duplicate values found in <enum 'Mistake'>: FOUR -> THREE

```

     @enum.verify

A [class](https://docs.python.org/3/reference/compound_stmts.html#class) decorator specifically for enumerations. Members from EnumCheck are used to specify which constraints should be checked on the decorated enumeration.

Added in version 3.11.     @enum.member

A decorator for use in enums: its target will become a member.

Added in version 3.11.     @enum.nonmember

A decorator for use in enums: its target will not become a member.

Added in version 3.11.     @enum.global_enum

A decorator to change the [str()](https://docs.python.org/3/builtins/stdtypes.html#str) and [repr()](https://docs.python.org/3/builtins/functions.html#repr) of an enum to show its members as belonging to the module instead of its class. Should only be used when the enum members are exported to the module global namespace (see [re.RegexFlag](by-subject/python/3/python-3-library-re.md) for an example).

Added in version 3.11.     enum.show_flag_values(value)

Return a list of all power-of-two integers contained in a flag value.

Added in version 3.11.     enum.bin(num, max_bits=None)

Like built-in bin(), except negative values are represented in two’s complement, and the leading bit always indicates sign (0 implies positive, 1 implies negative).

```
>>> import enum
>>> enum.bin(10)
'0b0 1010'
>>> enum.bin(~10)   # ~10 is -11
'0b1 0101'

```

Added in version 3.11.

## Notes

IntEnum, StrEnum, and IntFlag

These three enum types are designed to be drop-in replacements for existing integer- and string-based values; as such, they have extra limitations:
- __str__ uses the value and not the name of the enum member
- __format__, because it uses __str__, will also use the value of the enum member instead of its name

If you do not need/want those limitations, you can either create your own base class by mixing in the int or str type yourself:

```
>>> from enum import Enum
>>> class MyIntEnum(int, Enum):
...     pass

```

or you can reassign the appropriate [str()](https://docs.python.org/3/builtins/stdtypes.html#str), etc., in your enum:

```
>>> from enum import Enum, IntEnum
>>> class MyIntEnum(IntEnum):
...     __str__ = Enum.__str__

```
