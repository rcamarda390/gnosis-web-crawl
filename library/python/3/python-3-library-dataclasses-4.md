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
  - by-subject/python/3/python-3-library-dataclasses-3.md
  - by-subject/python/3/python-3-library-dataclasses-5.md
---

# dataclasses — Data Classes

> Source: https://docs.python.org/3/library/dataclasses.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use dataclasses — Data Classes: Module contents   @dataclasses.dataclass(*, init=True, repr=True, eq=True, order=False, unsa.

## Module contents   @dataclasses.dataclass(*, init=True, repr=True, eq=True, order=False, unsafe_hash=False, frozen=False, match_args=True, kw_only=False, slots=False, weakref_slot=False) (cont. 5)

[TypeError](https://docs.python.org/3/builtins/exceptions.html#TypeError) will be raised if a field without a default value follows a field with a default value. This is true whether this occurs in a single class, or as a result of class inheritance.    dataclasses.field(*, default=MISSING, default_factory=MISSING, init=True, repr=True, hash=None, compare=True, metadata=None, kw_only=MISSING, doc=None)

For common and simple use cases, no other functionality is required. There are, however, some dataclass features that require additional per-field information. To satisfy this need for additional information, you can replace the default field value with a call to the provided field() function. For example:

```
@dataclass
class C:
    mylist: list[int] = field(default_factory=list)

c = C()
c.mylist += [1, 2, 3]

```

As shown above, the MISSING value is a [sentinel](https://docs.python.org/3/builtins/functions.html#sentinel) object used to detect if some parameters are provided by the user. This sentinel is used because None is a valid value for some parameters with a distinct meaning. No code should directly use the MISSING value.

## Module contents   @dataclasses.dataclass(*, init=True, repr=True, eq=True, order=False, unsafe_hash=False, frozen=False, match_args=True, kw_only=False, slots=False, weakref_slot=False) (cont. 6)

The parameters to field() are:
- default: If provided, this will be the default value for this field. This is needed because the field() call itself replaces the normal position of the default value.
- default_factory: If provided, it must be a zero-argument callable that will be called when a default value is needed for this field. Among other purposes, this can be used to specify fields with mutable default values, as discussed below. It is an error to specify both default and default_factory.
- init: If true (the default), this field is included as a parameter to the generated [__init__()](https://docs.python.org/3/reference/datamodel.html#object.__init__) method.
- repr: If true (the default), this field is included in the string returned by the generated [__repr__()](https://docs.python.org/3/reference/datamodel.html#object.__repr__) method.
- hash: This can be a bool or None. If true, this field is included in the generated [__hash__()](https://docs.python.org/3/reference/datamodel.html#object.__hash__) method. If false, this field is excluded from the generated __hash__(). If None (the default), use the value of compare: this would normally be the expected behavior, since a field should be included in the hash if it’s used for comparisons. Setting this value to anything other than None is discouraged.
