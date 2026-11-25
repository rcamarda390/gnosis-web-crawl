---
title: "enum — Support for enumerations: Data types   class enum.EnumType (cont. 7)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/enum.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use enum — Support for enumerations: Data types   class enum.EnumType (cont. 7)."
relates_to:
  - by-subject/python/3/python-3-library-enum.md
  - by-subject/python/3/python-3-library-enum-5.md
  - by-subject/python/3/python-3-library-enum-7.md
---

# enum — Support for enumerations

> Source: https://docs.python.org/3/library/enum.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use enum — Support for enumerations: Data types   class enum.EnumType (cont. 7).

## Data types   class enum.EnumType (cont. 7)

```
>>> bool(Color.GREEN)
True
>>> bool(white)
True
>>> black = Color(0)
>>> bool(black)
False

```

     __or__(self, other)

Returns current flag binary or’ed with other:

```
>>> Color.RED | Color.GREEN
<Color.RED|GREEN: 3>

```

     __and__(self, other)

Returns current flag binary and’ed with other:

```
>>> purple & white
<Color.RED|BLUE: 5>
>>> purple & Color.GREEN
<Color: 0>

```

     __xor__(self, other)

Returns current flag binary xor’ed with other:

```
>>> purple ^ white
<Color.GREEN: 2>
>>> purple ^ Color.GREEN
<Color.RED|GREEN|BLUE: 7>

```

     __invert__(self)

Returns all the flags in type(self) that are not in self:

```
>>> ~white
<Color: 0>
>>> ~purple
<Color.GREEN: 2>
>>> ~Color.RED
<Color.GREEN|BLUE: 6>

```

     _numeric_repr_()

Function used to format any remaining unnamed numeric values. Default is the value’s repr; common choices are [hex()](https://docs.python.org/3/builtins/functions.html#hex) and [oct()](https://docs.python.org/3/builtins/functions.html#oct).

Note

Using auto with Flag results in integers that are powers of two, starting with 1.

Changed in version 3.11: The repr() of zero-valued flags has changed. It is now:

```
>>> Color(0)
<Color: 0>

```

      class enum.IntFlag

IntFlag is the same as Flag, but its members are also integers and can be used anywhere that an integer can be used.

```
>>> from enum import IntFlag, auto
>>> class Color(IntFlag):
...     RED = auto()
...     GREEN = auto()
...     BLUE = auto()
...
>>> Color.RED & 2
<Color: 0>
>>> Color.RED | 2
<Color.RED|GREEN: 3>

```

If any integer operation is performed with an IntFlag member, the result is not an IntFlag:

```
>>> Color.RED + 2
3

```

If a Flag operation is performed with an IntFlag member and:
- the result is a valid IntFlag: an IntFlag is returned
- the result is not a valid IntFlag: the result depends on the FlagBoundary setting

## Data types   class enum.EnumType (cont. 8)

The [repr()](https://docs.python.org/3/builtins/functions.html#repr) of unnamed zero-valued flags has changed. It is now:

```
>>> Color(0)
<Color: 0>

```

Note

Using auto with IntFlag results in integers that are powers of two, starting with 1.

Changed in version 3.11: [__str__()](https://docs.python.org/3/reference/datamodel.html#object.__str__) is now int.__str__() to better support the replacement of existing constants use-case. [__format__()](https://docs.python.org/3/reference/datamodel.html#object.__format__) was already int.__format__() for that same reason.

Inversion of an IntFlag now returns a positive value that is the union of all flags not in the given flag, rather than a negative value. This matches the existing Flag behavior.     class enum.ReprEnum

ReprEnum uses the repr() of Enum, but the [str()](https://docs.python.org/3/builtins/stdtypes.html#str) of the mixed-in data type:
- int.__str__() for IntEnum and IntFlag
- str.__str__() for StrEnum

Inherit from ReprEnum to keep the [str()](https://docs.python.org/3/builtins/stdtypes.html#str) / [format()](https://docs.python.org/3/builtins/functions.html#format) of the mixed-in data type instead of using the Enum-default str().

Added in version 3.11.     class enum.EnumCheck

EnumCheck contains the options used by the verify() decorator to ensure various constraints; failed constraints result in a [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError).   UNIQUE

Ensure that each value has only one name:

```
>>> from enum import Enum, verify, UNIQUE
>>> @verify(UNIQUE)
... class Color(Enum):
...     RED = 1
...     GREEN = 2
...     BLUE = 3
...     CRIMSON = 1
Traceback (most recent call last):
...
ValueError: aliases found in <enum 'Color'>: CRIMSON -> RED

```

     CONTINUOUS

Ensure that there are no missing values between the lowest-valued member and the highest-valued member:
