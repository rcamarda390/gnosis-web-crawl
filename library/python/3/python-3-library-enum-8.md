---
title: "enum — Support for enumerations: Supported _sunder_ names"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/enum.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use enum — Support for enumerations: Supported _sunder_ names."
relates_to:
  - by-subject/python/3/python-3-library-enum.md
  - by-subject/python/3/python-3-library-enum-7.md
  - by-subject/python/3/python-3-library-enum-9.md
---

# enum — Support for enumerations

> Source: https://docs.python.org/3/library/enum.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use enum — Support for enumerations: Supported _sunder_ names.

## Supported _sunder_ names

- _name_ – name of the member
- _value_ – value of the member; can be set in __new__
- _missing_() – a lookup function used when a value is not found; may be overridden
- _ignore_ – a list of names, either as a [list](https://docs.python.org/3/builtins/stdtypes.html#list) or a [str](https://docs.python.org/3/builtins/stdtypes.html#str), that will not be transformed into members, and will be removed from the final class
- _order_ – no longer used, kept for backward compatibility (class attribute, removed during class creation)
- _generate_next_value_() – used to get an appropriate value for an enum member; may be overridden
- _add_alias_() – adds a new name as an alias to an existing member.
- _add_value_alias_() – adds a new value as an alias to an existing member.
- While _sunder_ names are generally reserved for the further development of the Enum class and can not be used, some are explicitly allowed:
  - _repr_* (e.g. _repr_html_), as used in [IPython’s rich display](https://ipython.readthedocs.io/en/stable/config/integrating.html#rich-display)

Added in version 3.6: _missing_, _order_, _generate_next_value_

Added in version 3.7: _ignore_

Added in version 3.13: _add_alias_, _add_value_alias_, _repr_*

## Utilities and decorators   class enum.auto

auto can be used in place of a value. If used, the Enum machinery will call an Enum’s _generate_next_value_() to get an appropriate value. For Enum and IntEnum that appropriate value will be the highest value seen plus one; for Flag and IntFlag it will be the first power-of-two greater than the highest value seen; for StrEnum it will be the lower-cased version of the member’s name. Care must be taken if mixing auto() with manually specified values.

auto instances are only resolved when at the top level of an assignment, either by itself or as part of a tuple:
- FIRST = auto() will work (auto() is replaced with 1);
- SECOND = auto(), -2 will work (auto is replaced with 2, so 2, -2 is used to create the SECOND enum member;
- THIRD = [auto(), -3] will not work ([<auto instance>, -3] is used to create the THIRD enum member)

Changed in version 3.11.1: In prior versions, auto() had to be the only thing on the assignment line to work properly.

_generate_next_value_ can be overridden to customize the values used by auto.

Note

In version 3.13 the default _generate_next_value_ will always return the highest member value incremented by 1, and will fail if any member is an incompatible type.     @enum.property

A decorator similar to the built-in [@property](https://docs.python.org/3/builtins/functions.html#property), but specifically for enumerations. It allows member attributes to have the same names as members themselves.

Note

The property and the member must be defined in separate classes; for example, the value and name attributes are defined in the Enum class, and Enum subclasses can define members with the names value and name.

Added in version 3.11.     @enum.unique
