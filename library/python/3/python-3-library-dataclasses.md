---
title: "dataclasses — Data Classes"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/dataclasses.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use dataclasses — Data Classes."
relates_to:
  - by-subject/python/3/python-3-library-dataclasses-2.md
---

# dataclasses — Data Classes

> Source: https://docs.python.org/3/library/dataclasses.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use dataclasses — Data Classes.

Source code: [Lib/dataclasses.py](https://github.com/python/cpython/tree/3.15/Lib/dataclasses.py)

This module provides a decorator and functions for automatically adding generated [special methods](https://docs.python.org/3/glossary.html#term-special-method) such as [__init__()](https://docs.python.org/3/reference/datamodel.html#object.__init__) and [__repr__()](https://docs.python.org/3/reference/datamodel.html#object.__repr__) to user-defined classes. It was originally described in [PEP 557](https://peps.python.org/pep-0557/).

The member variables to use in these generated methods are defined using [PEP 526](https://peps.python.org/pep-0526/) type annotations. For example, this code:

```
from dataclasses import dataclass

@dataclass
class InventoryItem:
    """Class for keeping track of an item in inventory."""
    name: str
    unit_price: float
    quantity_on_hand: int = 0

    def total_cost(self) -> float:
        return self.unit_price * self.quantity_on_hand

```

will add, among other things, a __init__() that looks like:

```
def __init__(self, name: str, unit_price: float, quantity_on_hand: int = 0):
    self.name = name
    self.unit_price = unit_price
    self.quantity_on_hand = quantity_on_hand

```

Note that this method is automatically added to the class: it is not directly specified in the InventoryItem definition shown above.

Added in version 3.7.

## Module contents   @dataclasses.dataclass(*, init=True, repr=True, eq=True, order=False, unsafe_hash=False, frozen=False, match_args=True, kw_only=False, slots=False, weakref_slot=False)

This function is a [decorator](https://docs.python.org/3/glossary.html#term-decorator) that is used to add generated [special methods](https://docs.python.org/3/glossary.html#term-special-method) to classes, as described below.

The @dataclass decorator examines the class to find fields. A field is defined as a class variable that has a [type annotation](https://docs.python.org/3/glossary.html#term-variable-annotation). With two exceptions described below, nothing in @dataclass examines the type specified in the variable annotation.

The order of the fields in all of the generated methods is the order in which they appear in the class definition.

The @dataclass decorator will add various “dunder” methods to the class, described below. If any of the added methods already exist in the class, the behavior depends on the parameter, as documented below. The decorator returns the same class that it is called on; no new class is created.

If @dataclass is used just as a simple decorator with no parameters, it acts as if it has the default values documented in this signature. That is, these three uses of @dataclass are equivalent:

```
@dataclass
class C:
    ...

@dataclass()
class C:
    ...

@dataclass(init=True, repr=True, eq=True, order=False, unsafe_hash=False, frozen=False,
           match_args=True, kw_only=False, slots=False, weakref_slot=False)
class C:
    ...

```

The parameters to @dataclass are:
- init: If true (the default), a [__init__()](https://docs.python.org/3/reference/datamodel.html#object.__init__) method will be generated.

If the class already defines __init__(), this parameter is ignored.
- repr: If true (the default), a [__repr__()](https://docs.python.org/3/reference/datamodel.html#object.__repr__) method will be generated. The generated repr string will have the class name and the name and repr of each field, in the order they are defined in the class. Fields that are marked as being excluded from the repr are not included. For example: InventoryItem(name='widget', unit_price=3.0, quantity_on_hand=10).
