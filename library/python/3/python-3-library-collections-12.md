---
title: "collections — Container datatypes: namedtuple() Factory Function for Tuples with Named Fields (cont. 2)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/collections.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use collections — Container datatypes: namedtuple() Factory Function for Tuples with Named Fields (cont. 2)."
relates_to:
  - by-subject/python/3/python-3-library-collections.md
  - by-subject/python/3/python-3-library-collections-11.md
  - by-subject/python/3/python-3-library-collections-13.md
---

# collections — Container datatypes

> Source: https://docs.python.org/3/library/collections.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use collections — Container datatypes: namedtuple() Factory Function for Tuples with Named Fields (cont. 2).

## namedtuple() Factory Function for Tuples with Named Fields (cont. 2)

In addition to the methods inherited from tuples, named tuples support three additional methods and two attributes. To prevent conflicts with field names, the method and attribute names start with an underscore.   classmethod somenamedtuple._make(iterable, /)

Class method that makes a new instance from an existing sequence or iterable.

```
>>> t = [11, 22]
>>> Point._make(t)
Point(x=11, y=22)

```

     somenamedtuple._asdict()

Return a new [dict](https://docs.python.org/3/builtins/stdtypes.html#dict) which maps field names to their corresponding values:

```
>>> p = Point(x=11, y=22)
>>> p._asdict()
{'x': 11, 'y': 22}

```

Changed in version 3.1: Returns an OrderedDict instead of a regular [dict](https://docs.python.org/3/builtins/stdtypes.html#dict).

Changed in version 3.8: Returns a regular [dict](https://docs.python.org/3/builtins/stdtypes.html#dict) instead of an OrderedDict. As of Python 3.7, regular dicts are guaranteed to be ordered. If the extra features of OrderedDict are required, the suggested remediation is to cast the result to the desired type: OrderedDict(nt._asdict()).     somenamedtuple._replace(**kwargs)

Return a new instance of the named tuple replacing specified fields with new values:

```
>>> p = Point(x=11, y=22)
>>> p._replace(x=33)
Point(x=33, y=22)

>>> for partnum, record in inventory.items():
...     inventory[partnum] = record._replace(price=newprices[partnum], timestamp=time.now())

```

Named tuples are also supported by generic function [copy.replace()](https://docs.python.org/3/library/copy.html#copy.replace).

Changed in version 3.13: Raise [TypeError](https://docs.python.org/3/builtins/exceptions.html#TypeError) instead of [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) for invalid keyword arguments.     somenamedtuple._fields

Tuple of strings listing the field names. Useful for introspection and for creating new named tuple types from existing named tuples.

## namedtuple() Factory Function for Tuples with Named Fields (cont. 3)

```
>>> p._fields            # view the field names
('x', 'y')

>>> Color = namedtuple('Color', 'red green blue')
>>> Pixel = namedtuple('Pixel', Point._fields + Color._fields)
>>> Pixel(11, 22, 128, 255, 0)
Pixel(x=11, y=22, red=128, green=255, blue=0)

```

     somenamedtuple._field_defaults

Dictionary mapping field names to default values.

```
>>> Account = namedtuple('Account', ['type', 'balance'], defaults=[0])
>>> Account._field_defaults
{'balance': 0}
>>> Account('premium')
Account(type='premium', balance=0)

```

To retrieve a field whose name is stored in a string, use the [getattr()](https://docs.python.org/3/builtins/functions.html#getattr) function:

```
>>> getattr(p, 'x')
11

```

To convert a dictionary to a named tuple, use the double-star-operator (as described in [Unpacking Argument Lists](https://docs.python.org/3/tutorial/controlflow.html#tut-unpacking-arguments)):

```
>>> d = {'x': 11, 'y': 22}
>>> Point(**d)
Point(x=11, y=22)

```

Since a named tuple is a regular Python class, it is easy to add or change functionality with a subclass. Here is how to add a calculated field and a fixed-width print format:

```
>>> class Point(namedtuple('Point', ['x', 'y'])):
...     __slots__ = ()
...     @property
...     def hypot(self):
...         return (self.x ** 2 + self.y ** 2) ** 0.5
...     def __str__(self):
...         return 'Point: x=%6.3f  y=%6.3f  hypot=%6.3f' % (self.x, self.y, self.hypot)

>>> for p in Point(3, 4), Point(14, 5/7):
...     print(p)
Point: x= 3.000  y= 4.000  hypot= 5.000
Point: x=14.000  y= 0.714  hypot=14.018

```

The subclass shown above sets __slots__ to an empty tuple. This helps keep memory requirements low by preventing the creation of instance dictionaries.

Subclassing is not useful for adding new, stored fields. Instead, simply create a new named tuple type from the _fields attribute:

```
>>> Point3D = namedtuple('Point3D', Point._fields + ('z',))

```
