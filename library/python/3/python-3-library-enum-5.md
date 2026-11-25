---
title: "enum — Support for enumerations: Data types   class enum.EnumType (cont. 5)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/enum.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use enum — Support for enumerations: Data types   class enum.EnumType (cont. 5)."
relates_to:
  - by-subject/python/3/python-3-library-enum.md
  - by-subject/python/3/python-3-library-enum-4.md
  - by-subject/python/3/python-3-library-enum-6.md
---

# enum — Support for enumerations

> Source: https://docs.python.org/3/library/enum.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use enum — Support for enumerations: Data types   class enum.EnumType (cont. 5).

## Data types   class enum.EnumType (cont. 5)

Changed in version 3.12: Added [Dataclass support](https://docs.python.org/3/howto/enum.html#enum-dataclass-support).    _add_alias_()

Adds a new name as an alias to an existing member:

```
>>> Color.RED._add_alias_("ERROR")
>>> Color.ERROR
<Color.RED: 1>

```

Raises a [NameError](https://docs.python.org/3/builtins/exceptions.html#NameError) if the name is already assigned to a different member.

Added in version 3.13.     _add_value_alias_()

Adds a new value as an alias to an existing member:

```
>>> Color.RED._add_value_alias_(42)
>>> Color(42)
<Color.RED: 1>

```

Raises a [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) if the value is already linked with a different member.

See [MultiValueEnum](https://docs.python.org/3/howto/enum.html#multi-value-enum) for an example.

Added in version 3.13.      class enum.IntEnum

IntEnum is the same as Enum, but its members are also integers and can be used anywhere that an integer can be used. If any integer operation is performed with an IntEnum member, the resulting value loses its enumeration status.

```
>>> from enum import IntEnum
>>> class Number(IntEnum):
...     ONE = 1
...     TWO = 2
...     THREE = 3
...
>>> Number.THREE
<Number.THREE: 3>
>>> Number.ONE + Number.TWO
3
>>> Number.THREE + 5
8
>>> Number.THREE == 3
True

```

Note

Using auto with IntEnum results in integers of increasing value, starting with 1.

Changed in version 3.11: [__str__()](https://docs.python.org/3/reference/datamodel.html#object.__str__) is now int.__str__() to better support the replacement of existing constants use-case. [__format__()](https://docs.python.org/3/reference/datamodel.html#object.__format__) was already int.__format__() for that same reason.     class enum.StrEnum

StrEnum is the same as Enum, but its members are also strings and can be used in most of the same places that a string can be used. The result of any string operation performed on or with a StrEnum member is not part of the enumeration.

## Data types   class enum.EnumType (cont. 6)

```
>>> from enum import StrEnum, auto
>>> class Color(StrEnum):
...     RED = 'r'
...     GREEN = 'g'
...     BLUE = 'b'
...     UNKNOWN = auto()
...
>>> Color.RED
<Color.RED: 'r'>
>>> Color.UNKNOWN
<Color.UNKNOWN: 'unknown'>
>>> str(Color.UNKNOWN)
'unknown'

```

Note

There are places in the stdlib that check for an exact [str](https://docs.python.org/3/builtins/stdtypes.html#str) instead of a str subclass (i.e. type(unknown) == str instead of isinstance(unknown, str)), and in those locations you will need to use str(MyStrEnum.MY_MEMBER).

Note

Using auto with StrEnum results in the lower-cased member name as the value.

Note

[__str__()](https://docs.python.org/3/reference/datamodel.html#object.__str__) is str.__str__() to better support the replacement of existing constants use-case. [__format__()](https://docs.python.org/3/reference/datamodel.html#object.__format__) is likewise str.__format__() for that same reason.

Added in version 3.11.     class enum.Flag

Flag is the same as Enum, but its members support the bitwise operators & (AND), | (OR), ^ (XOR), and ~ (INVERT); the results of those operations are (aliases of) members of the enumeration.   __contains__(self, value)

Returns True if value is in self:

```
>>> from enum import Flag, auto
>>> class Color(Flag):
...     RED = auto()
...     GREEN = auto()
...     BLUE = auto()
...
>>> purple = Color.RED | Color.BLUE
>>> white = Color.RED | Color.GREEN | Color.BLUE
>>> Color.GREEN in purple
False
>>> Color.GREEN in white
True
>>> purple in white
True
>>> white in purple
False

```

     __iter__(self)

Returns all contained non-alias members:

```
>>> list(Color.RED)
[<Color.RED: 1>]
>>> list(purple)
[<Color.RED: 1>, <Color.BLUE: 4>]

```

Added in version 3.11.     __len__(self)

Returns number of members in flag:

```
>>> len(Color.GREEN)
1
>>> len(white)
3

```

Added in version 3.11.     __bool__(self)

Returns True if any members in flag, False otherwise:
