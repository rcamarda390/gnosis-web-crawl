---
title: "enum — Support for enumerations: Data types   class enum.EnumType (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/enum.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use enum — Support for enumerations: Data types   class enum.EnumType (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-library-enum.md
  - by-subject/python/3/python-3-library-enum-2.md
  - by-subject/python/3/python-3-library-enum-4.md
---

# enum — Support for enumerations

> Source: https://docs.python.org/3/library/enum.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use enum — Support for enumerations: Data types   class enum.EnumType (cont. 1).

## Data types   class enum.EnumType (cont. 1)

     __getitem__(cls, name)

Returns the Enum member in cls matching name, or raises a [KeyError](https://docs.python.org/3/builtins/exceptions.html#KeyError):

```
>>> Color['BLUE']
<Color.BLUE: 3>

```

     __iter__(cls)

Returns each member in cls in definition order:

```
>>> list(Color)
[<Color.RED: 1>, <Color.GREEN: 2>, <Color.BLUE: 3>]

```

     __len__(cls)

Returns the number of members in cls:

```
>>> len(Color)
3

```

     __members__

Returns a mapping of every enum name to its member, including aliases    __reversed__(cls)

Returns each member in cls in reverse definition order:

```
>>> list(reversed(Color))
[<Color.BLUE: 3>, <Color.GREEN: 2>, <Color.RED: 1>]

```

      class enum.Enum

Enum is the base class for all enum enumerations.   name

The name used to define the Enum member:

```
>>> Color.BLUE.name
'BLUE'

```

     value

The value given to the Enum member:

```
>>> Color.RED.value
1

```

Value of the member, can be set in __new__().

Note

Enum member values

Member values can be anything: [int](https://docs.python.org/3/builtins/functions.html#int), [str](https://docs.python.org/3/builtins/stdtypes.html#str), etc. If the exact value is unimportant you may use auto instances and an appropriate value will be chosen for you. See auto for the details.

While mutable/unhashable values, such as [dict](https://docs.python.org/3/builtins/stdtypes.html#dict), [list](https://docs.python.org/3/builtins/stdtypes.html#list) or a mutable [dataclass](by-subject/python/3/python-3-library-dataclasses.md), can be used, they will have a quadratic performance impact during creation relative to the total number of mutable/unhashable values in the enum.     _name_

Name of the member.    _value_

Value of the member, can be set in __new__().    _order_

No longer used, kept for backward compatibility. (class attribute, removed during class creation).

## Data types   class enum.EnumType (cont. 2)

The _order_ attribute can be provided to help keep Python 2 / Python 3 code in sync. It will be checked against the actual order of the enumeration and raise an error if the two do not match:

```
>>> class Color(Enum):
...     _order_ = 'RED GREEN BLUE'
...     RED = 1
...     BLUE = 3
...     GREEN = 2
...
Traceback (most recent call last):
...
TypeError: member order does not match _order_:
   ['RED', 'BLUE', 'GREEN']
   ['RED', 'GREEN', 'BLUE']

```

Note

In Python 2 code the _order_ attribute is necessary as definition order is lost before it can be recorded.

Added in version 3.6.     _ignore_

_ignore_ is only used during creation and is removed from the enumeration once creation is complete.

_ignore_ is a list of names that will not become members, and whose names will also be removed from the completed enumeration. See [TimePeriod](https://docs.python.org/3/howto/enum.html#enum-time-period) for an example.

Added in version 3.7.     __dir__(self)

Returns ['__class__', '__doc__', '__module__', 'name', 'value'] and any public methods defined on self.__class__:

```
>>> from enum import Enum
>>> import datetime as dt
>>> class Weekday(Enum):
...     MONDAY = 1
...     TUESDAY = 2
...     WEDNESDAY = 3
...     THURSDAY = 4
...     FRIDAY = 5
...     SATURDAY = 6
...     SUNDAY = 7
...     @classmethod
...     def today(cls):
...         print(f'today is {cls(dt.date.today().isoweekday()).name}')
...
>>> dir(Weekday.SATURDAY)
['__class__', '__doc__', '__eq__', '__hash__', '__module__', 'name', 'today', 'value']

```

     _generate_next_value_(name, start, count, last_values)

 name:

The name of the member being defined (e.g. ‘RED’).  start:

The start value for the Enum; the default is 1.  count:

The number of members currently defined, not including this one.  last_values:

A list of the previous values.

A staticmethod that is used to determine the next value returned by auto.

Note
