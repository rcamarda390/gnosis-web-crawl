---
title: "typing — Support for type hints: Functions and decorators   typing.cast(typ, val) (cont. 3)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/typing.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use typing — Support for type hints: Functions and decorators   typing.cast(typ, val) (cont. 3)."
relates_to:
  - by-subject/python/3/python-3-library-typing.md
  - by-subject/python/3/python-3-library-typing-29.md
  - by-subject/python/3/python-3-library-typing-31.md
---

# typing — Support for type hints

> Source: https://docs.python.org/3/library/typing.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use typing — Support for type hints: Functions and decorators   typing.cast(typ, val) (cont. 3).

## Functions and decorators   typing.cast(typ, val) (cont. 3)

The arguments to the @dataclass_transform decorator can be used to customize the default behaviors of the decorated class, metaclass, or function:  Parameters:
- eq_default ([bool](https://docs.python.org/3/builtins/functions.html#bool)) – Indicates whether the eq parameter is assumed to be True or False if it is omitted by the caller. Defaults to True.
- order_default ([bool](https://docs.python.org/3/builtins/functions.html#bool)) – Indicates whether the order parameter is assumed to be True or False if it is omitted by the caller. Defaults to False.
- kw_only_default ([bool](https://docs.python.org/3/builtins/functions.html#bool)) – Indicates whether the kw_only parameter is assumed to be True or False if it is omitted by the caller. Defaults to False.
- frozen_default ([bool](https://docs.python.org/3/builtins/functions.html#bool)) –

Indicates whether the frozen parameter is assumed to be True or False if it is omitted by the caller. Defaults to False.

Added in version 3.12.
- field_specifiers ([tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[ [Callable](https://docs.python.org/3/library/collections.abc.html#collections.abc.Callable)..., [Any], ...]) – Specifies a static list of supported classes or functions that describe fields, similar to [dataclasses.field()](by-subject/python/3/python-3-library-dataclasses.md). Defaults to ().
- **kwargs (Any) – Arbitrary other keyword arguments are accepted in order to allow for possible future extensions.

Type checkers recognize the following optional parameters on field specifiers:

## Functions and decorators   typing.cast(typ, val) (cont. 4)

 Recognised parameters for field specifiers
|  Parameter name |   Description |
|  init |   Indicates whether the field should be included in the synthesized __init__ method. If unspecified, init defaults to True. |
|  default |   Provides the default value for the field. |
|  default_factory |   Provides a runtime callback that returns the default value for the field. If neither default nor default_factory are specified, the field is assumed to have no default value and must be provided a value when the class is instantiated. |
|  factory |   An alias for the default_factory parameter on field specifiers. |
|  kw_only |   Indicates whether the field should be marked as keyword-only. If True, the field will be keyword-only. If False, it will not be keyword-only. If unspecified, the value of the kw_only parameter on the object decorated with @dataclass_transform will be used, or if that is unspecified, the value of kw_only_default on @dataclass_transform will be used. |
|  alias |   Provides an alternative name for the field. This alternative name is used in the synthesized __init__ method. |

At runtime, this decorator records its arguments in the __dataclass_transform__ attribute on the decorated object. It has no other runtime effect.

See [PEP 681](https://peps.python.org/pep-0681/) for more details.

Added in version 3.11.     @typing.overload

Decorator for creating overloaded functions and methods.

The @overload decorator allows describing functions and methods that support multiple different combinations of argument types. A series of @overload-decorated definitions must be followed by exactly one non-@overload-decorated definition (for the same function/method).
