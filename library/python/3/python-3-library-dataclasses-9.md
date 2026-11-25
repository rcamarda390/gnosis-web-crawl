---
title: "dataclasses — Data Classes: Inheritance"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/dataclasses.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use dataclasses — Data Classes: Inheritance."
relates_to:
  - by-subject/python/3/python-3-library-dataclasses.md
  - by-subject/python/3/python-3-library-dataclasses-8.md
  - by-subject/python/3/python-3-library-dataclasses-10.md
---

# dataclasses — Data Classes

> Source: https://docs.python.org/3/library/dataclasses.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use dataclasses — Data Classes: Inheritance.

## Inheritance

When the dataclass is being created by the @dataclass decorator, it looks through all of the class’s base classes in reverse MRO (that is, starting at [object](https://docs.python.org/3/builtins/functions.html#object)) and, for each dataclass that it finds, adds the fields from that base class to an ordered mapping of fields. After all of the base class fields are added, it adds its own fields to the ordered mapping. All of the generated methods will use this combined, calculated ordered mapping of fields. Because the fields are in insertion order, derived classes override base classes. An example:

```
@dataclass
class Base:
    x: Any = 15.0
    y: int = 0

@dataclass
class C(Base):
    z: int = 10
    x: int = 15

```

The final list of fields is, in order, x, y, z. The final type of x is [int](https://docs.python.org/3/builtins/functions.html#int), as specified in class C.

The generated [__init__()](https://docs.python.org/3/reference/datamodel.html#object.__init__) method for C will look like:

```
def __init__(self, x: int = 15, y: int = 0, z: int = 10):

```

## Re-ordering of keyword-only parameters in __init__()

After the parameters needed for [__init__()](https://docs.python.org/3/reference/datamodel.html#object.__init__) are computed, any keyword-only parameters are moved to come after all regular (non-keyword-only) parameters. This is a requirement of how keyword-only parameters are implemented in Python: they must come after non-keyword-only parameters.

In this example, Base.y, Base.w, and D.t are keyword-only fields, and Base.x and D.z are regular fields:

```
@dataclass
class Base:
    x: Any = 15.0
    _: KW_ONLY
    y: int = 0
    w: int = 1

@dataclass
class D(Base):
    z: int = 10
    t: int = field(kw_only=True, default=0)

```

The generated __init__() method for D will look like:

```
def __init__(self, x: Any = 15.0, z: int = 10, *, y: int = 0, w: int = 1, t: int = 0):

```

Note that the parameters have been re-ordered from how they appear in the list of fields: parameters derived from regular fields are followed by parameters derived from keyword-only fields.

The relative ordering of keyword-only parameters is maintained in the re-ordered __init__() parameter list.

## Default factory functions

If a field() specifies a default_factory, it is called with zero arguments when a default value for the field is needed. For example, to create a new instance of a list, use:

```
mylist: list = field(default_factory=list)

```

If a field is excluded from [__init__()](https://docs.python.org/3/reference/datamodel.html#object.__init__) (using init=False) and the field also specifies default_factory, then the default factory function will always be called from the generated __init__() function. This happens because there is no other way to give the field an initial value.
