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
  - by-subject/python/3/python-3-library-dataclasses-6.md
  - by-subject/python/3/python-3-library-dataclasses-8.md
---

# dataclasses — Data Classes

> Source: https://docs.python.org/3/library/dataclasses.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use dataclasses — Data Classes: Module contents   @dataclasses.dataclass(*, init=True, repr=True, eq=True, order=False, unsa.

## Module contents   @dataclasses.dataclass(*, init=True, repr=True, eq=True, order=False, unsafe_hash=False, frozen=False, match_args=True, kw_only=False, slots=False, weakref_slot=False) (cont. 11)

The newly returned object is created by calling the [__init__()](https://docs.python.org/3/reference/datamodel.html#object.__init__) method of the dataclass. This ensures that __post_init__(), if present, is also called.

Init-only variables without default values, if any exist, must be specified on the call to replace() so that they can be passed to __init__() and __post_init__().

It is an error for changes to contain any fields that are defined as having init=False. A [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) will be raised in this case.

Be forewarned about how init=False fields work during a call to replace(). They are not copied from the source object, but rather are initialized in __post_init__(), if they’re initialized at all. It is expected that init=False fields will be rarely and judiciously used. If they are used, it might be wise to have alternate class constructors, or perhaps a custom replace() (or similarly named) method which handles instance copying.

Dataclass instances are also supported by generic function [copy.replace()](https://docs.python.org/3/library/copy.html#copy.replace).    dataclasses.is_dataclass(obj)

Return True if its parameter is a dataclass (including subclasses of a dataclass, but not including [generic aliases](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias)) or an instance of one, otherwise return False.

If you need to know if a class is an instance of a dataclass (and not a dataclass itself), then add a further check for not isinstance(obj, type):

```
def is_dataclass_instance(obj):
    return is_dataclass(obj) and not isinstance(obj, type)

```

     dataclasses.MISSING

A [sentinel](https://docs.python.org/3/builtins/functions.html#sentinel) object signifying a missing default or default_factory.

Changed in version 3.15: MISSING is now a [sentinel](https://docs.python.org/3/builtins/functions.html#sentinel) object.     dataclasses.KW_ONLY

## Module contents   @dataclasses.dataclass(*, init=True, repr=True, eq=True, order=False, unsafe_hash=False, frozen=False, match_args=True, kw_only=False, slots=False, weakref_slot=False) (cont. 12)

A [sentinel](https://docs.python.org/3/builtins/functions.html#sentinel) object used as a type annotation. Any fields after a pseudo-field with the type of KW_ONLY are marked as keyword-only fields. Note that a pseudo-field of type KW_ONLY is otherwise completely ignored. This includes the name of such a field. By convention, a name of _ is used for a KW_ONLY field. Keyword-only fields signify [__init__()](https://docs.python.org/3/reference/datamodel.html#object.__init__) parameters that must be specified as keywords when the class is instantiated.

In this example, the fields y and z will be marked as keyword-only fields:

```
@dataclass
class Point:
    x: float
    _: KW_ONLY
    y: float
    z: float

p = Point(0, y=1.5, z=2.0)

```

In a single dataclass, it is an error to specify more than one field whose type is KW_ONLY.

Added in version 3.10.

Changed in version 3.15: KW_ONLY is now a [sentinel](https://docs.python.org/3/builtins/functions.html#sentinel) object.     exception dataclasses.FrozenInstanceError

Raised when an implicitly defined [__setattr__()](https://docs.python.org/3/reference/datamodel.html#object.__setattr__) or [__delattr__()](https://docs.python.org/3/reference/datamodel.html#object.__delattr__) is called on a dataclass which was defined with frozen=True. It is a subclass of [AttributeError](https://docs.python.org/3/builtins/exceptions.html#AttributeError).
