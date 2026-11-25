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
  - by-subject/python/3/python-3-library-dataclasses-4.md
  - by-subject/python/3/python-3-library-dataclasses-6.md
---

# dataclasses — Data Classes

> Source: https://docs.python.org/3/library/dataclasses.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use dataclasses — Data Classes: Module contents   @dataclasses.dataclass(*, init=True, repr=True, eq=True, order=False, unsa.

## Module contents   @dataclasses.dataclass(*, init=True, repr=True, eq=True, order=False, unsafe_hash=False, frozen=False, match_args=True, kw_only=False, slots=False, weakref_slot=False) (cont. 7)

One possible reason to set hash=False but compare=True would be if a field is expensive to compute a hash value for, that field is needed for equality testing, and there are other fields that contribute to the type’s hash value. Even if a field is excluded from the hash, it will still be used for comparisons.
- compare: If true (the default), this field is included in the generated equality and comparison methods ([__eq__()](https://docs.python.org/3/reference/datamodel.html#object.__eq__), [__gt__()](https://docs.python.org/3/reference/datamodel.html#object.__gt__), et al.).
- metadata: This can be a mapping or None. None is treated as an empty dict. This value is wrapped in [MappingProxyType()](https://docs.python.org/3/library/types.html#types.MappingProxyType) to make it read-only, and exposed on the Field object. It is not used at all by Data Classes, and is provided as a third-party extension mechanism. Multiple third-parties can each have their own key, to use as a namespace in the metadata.
- kw_only: If true, this field will be marked as keyword-only. This is used when the generated [__init__()](https://docs.python.org/3/reference/datamodel.html#object.__init__) method’s parameters are computed.

Keyword-only fields are also not included in __match_args__.

Added in version 3.10.
- doc: optional docstring for this field.

Added in version 3.14.

If the default value of a field is specified by a call to field(), then the class attribute for this field will be replaced by the specified default value. If default is not provided, then the class attribute will be deleted. The intent is that after the @dataclass decorator runs, the class attributes will all contain the default values for the fields, just as if the default value itself were specified. For example, after:

```
@dataclass
class C:
    x: int
    y: int = field(repr=False)
    z: int = field(repr=False, default=10)
    t: int = 20

```

## Module contents   @dataclasses.dataclass(*, init=True, repr=True, eq=True, order=False, unsafe_hash=False, frozen=False, match_args=True, kw_only=False, slots=False, weakref_slot=False) (cont. 8)

The class attribute C.z will be 10, the class attribute C.t will be 20, and the class attributes C.x and C.y will not be set.

Changed in version 3.15: If metadata is None, use an empty [frozendict](https://docs.python.org/3/builtins/stdtypes.html#frozendict), instead of a [MappingProxyType()](https://docs.python.org/3/library/types.html#types.MappingProxyType) of an empty [dict](https://docs.python.org/3/builtins/stdtypes.html#dict).     class dataclasses.Field

Field objects describe each defined field. These objects are created internally, and are returned by the fields() module-level method (see below). Users should never instantiate a Field object directly. Its documented attributes are:
- name: The name of the field.
- type: The type of the field.
- default, default_factory, init, repr, hash, compare, metadata, and kw_only have the identical meaning and values as they do in the field() function.

Other attributes may exist, but they are private and must not be inspected or relied on.    class dataclasses.InitVar

InitVar[T] type annotations describe variables that are init-only. Fields annotated with InitVar are considered pseudo-fields, and thus are neither returned by the fields() function nor used in any way except adding them as parameters to [__init__()](https://docs.python.org/3/reference/datamodel.html#object.__init__) and an optional __post_init__().    dataclasses.fields(class_or_instance)

Returns a tuple of Field objects that define the fields for this dataclass. Accepts either a dataclass, or an instance of a dataclass. Raises [TypeError](https://docs.python.org/3/builtins/exceptions.html#TypeError) if not passed a dataclass or instance of one. Does not return pseudo-fields which are ClassVar or InitVar.    dataclasses.asdict(obj, *, dict_factory=dict)
