---
title: "dataclasses — Data Classes: Mutable default values"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/dataclasses.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use dataclasses — Data Classes: Mutable default values."
relates_to:
  - by-subject/python/3/python-3-library-dataclasses.md
  - by-subject/python/3/python-3-library-dataclasses-9.md
---

# dataclasses — Data Classes

> Source: https://docs.python.org/3/library/dataclasses.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use dataclasses — Data Classes: Mutable default values.

## Mutable default values

Python stores default member variable values in class attributes. Consider this example, not using dataclasses:

```
class C:
    x = []
    def add(self, element):
        self.x.append(element)

o1 = C()
o2 = C()
o1.add(1)
o2.add(2)
assert o1.x == [1, 2]
assert o1.x is o2.x

```

Note that the two instances of class C share the same class variable x, as expected.

Using dataclasses, if this code was valid:

```
@dataclass
class D:
    x: list = []      # This code raises ValueError
    def add(self, element):
        self.x.append(element)

```

it would generate code similar to:

```
class D:
    x = []
    def __init__(self, x=x):
        self.x = x
    def add(self, element):
        self.x.append(element)

assert D().x is D().x

```

This has the same issue as the original example using class C. That is, two instances of class D that do not specify a value for x when creating a class instance will share the same copy of x. Because dataclasses just use normal Python class creation they also share this behavior. There is no general way for Data Classes to detect this condition. Instead, the @dataclass decorator will raise a [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) if it detects an unhashable default parameter. The assumption is that if a value is unhashable, it is mutable. This is a partial solution, but it does protect against many common errors.

Using default factory functions is a way to create new instances of mutable types as default values for fields:

```
@dataclass
class D:
    x: list = field(default_factory=list)

assert D().x is not D().x

```

Changed in version 3.11: Instead of looking for and disallowing objects of type [list](https://docs.python.org/3/builtins/stdtypes.html#list), [dict](https://docs.python.org/3/builtins/stdtypes.html#dict), or [set](https://docs.python.org/3/builtins/stdtypes.html#set), unhashable objects are now not allowed as default values. Unhashability is used to approximate mutability.

## Descriptor-typed fields

Fields that are assigned [descriptor objects](https://docs.python.org/3/reference/datamodel.html#descriptors) as their default value have the following special behaviors:
- The value for the field passed to the dataclass’s [__init__()](https://docs.python.org/3/reference/datamodel.html#object.__init__) method is passed to the descriptor’s [__set__()](https://docs.python.org/3/reference/datamodel.html#object.__set__) method rather than overwriting the descriptor object.
- Similarly, when getting or setting the field, the descriptor’s [__get__()](https://docs.python.org/3/reference/datamodel.html#object.__get__) or __set__() method is called rather than returning or overwriting the descriptor object.
- To determine whether a field contains a default value, @dataclass will call the descriptor’s __get__() method using its class access form: descriptor.__get__(obj=None, type=cls). If the descriptor returns a value in this case, it will be used as the field’s default. On the other hand, if the descriptor raises [AttributeError](https://docs.python.org/3/builtins/exceptions.html#AttributeError) in this situation, no default value will be provided for the field.

```
class IntConversionDescriptor:
    def __init__(self, *, default):
        self._default = default

    def __set_name__(self, owner, name):
        self._name = "_" + name

    def __get__(self, obj, type):
        if obj is None:
            return self._default

        return getattr(obj, self._name, self._default)

    def __set__(self, obj, value):
        setattr(obj, self._name, int(value))

@dataclass
class InventoryItem:
    quantity_on_hand: IntConversionDescriptor = IntConversionDescriptor(default=100)

i = InventoryItem()
print(i.quantity_on_hand)   # 100
i.quantity_on_hand = 2.5    # calls __set__ with 2.5
print(i.quantity_on_hand)   # 2

```

Note that if a field is annotated with a descriptor type, but is not assigned a descriptor object as its default value, the field will act like a normal field.
