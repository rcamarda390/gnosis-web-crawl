---
title: "typing — Support for type hints: Introspection helpers   typing.get_type_hints(obj, globalns=None, localns=None, include"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/typing.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use typing — Support for type hints: Introspection helpers   typing.get_type_hints(obj, globalns=None, localns=None, include."
relates_to:
  - by-subject/python/3/python-3-library-typing.md
  - by-subject/python/3/python-3-library-typing-33.md
  - by-subject/python/3/python-3-library-typing-35.md
---

# typing — Support for type hints

> Source: https://docs.python.org/3/library/typing.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use typing — Support for type hints: Introspection helpers   typing.get_type_hints(obj, globalns=None, localns=None, include.

## Introspection helpers   typing.get_type_hints(obj, globalns=None, localns=None, include_extras=False, *, format=Format.VALUE) (cont. 2)

```
assert get_origin(str) is None
assert get_origin(Dict[str, int]) is dict
assert get_origin(Union[int, str]) is Union
assert get_origin(Annotated[str, "metadata"]) is Annotated
P = ParamSpec('P')
assert get_origin(P.args) is P
assert get_origin(P.kwargs) is P

```

Added in version 3.8.     typing.get_args(tp)

Get type arguments with all substitutions performed: for a typing object of the form X[Y, Z, ...] return (Y, Z, ...).

If X is a union or Literal contained in another generic type, the order of (Y, Z, ...) may be different from the order of the original arguments [Y, Z, ...] due to type caching. Return () for unsupported objects.

Examples:

```
assert get_args(int) == ()
assert get_args(Dict[int, str]) == (int, str)
assert get_args(Union[int, str]) == (int, str)

```

Added in version 3.8.     typing.get_protocol_members(tp)

Return the set of members defined in a Protocol.

```
>>> from typing import Protocol, get_protocol_members
>>> class P(Protocol):
...     def a(self) -> str: ...
...     b: int
>>> get_protocol_members(P) == frozenset({'a', 'b'})
True

```

Raise [TypeError](https://docs.python.org/3/builtins/exceptions.html#TypeError) for arguments that are not Protocols.

Added in version 3.13.     typing.is_protocol(tp)

Determine if a type is a Protocol.

For example:

```
class P(Protocol):
    def a(self) -> str: ...
    b: int

assert is_protocol(P)
assert not is_protocol(int)

```

This function only returns true for Protocol classes, not for [generic aliases](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias) of them:

```
class GenericP[T](Protocol):
    def a(self) -> T: ...
    b: int

assert not is_protocol(GenericP[int])

```

Added in version 3.13.     typing.is_typeddict(tp)

Check if a type is a TypedDict.

For example:

## Introspection helpers   typing.get_type_hints(obj, globalns=None, localns=None, include_extras=False, *, format=Format.VALUE) (cont. 3)

```
class Film(TypedDict):
    title: str
    year: int

assert is_typeddict(Film)
assert not is_typeddict(list | str)

# TypedDict is a factory for creating typed dicts,
# not a typed dict itself
assert not is_typeddict(TypedDict)

```

This function only returns true for TypedDict classes, not for [generic aliases](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias) of them:

```
class GenericFilm[T](TypedDict):
    title: str
    year: T

assert not is_typeddict(GenericFilm[int])

```

Added in version 3.10.     class typing.ForwardRef

Class used for internal typing representation of string forward references.

For example, List["SomeClass"] is implicitly transformed into List[ForwardRef("SomeClass")]. ForwardRef should not be instantiated by a user, but may be used by introspection tools.

Note

[PEP 585](https://peps.python.org/pep-0585/) generic types such as list["SomeClass"] will not be implicitly transformed into list[ForwardRef("SomeClass")] and thus will not automatically resolve to list[SomeClass].

Added in version 3.7.4.

Changed in version 3.14: This is now an alias for [annotationlib.ForwardRef](https://docs.python.org/3/library/annotationlib.html#annotationlib.ForwardRef). Several undocumented behaviors of this class have been changed; for example, after a ForwardRef has been evaluated, the evaluated value is no longer cached.     typing.evaluate_forward_ref(forward_ref, *, owner=None, globals=None, locals=None, type_params=None, format=annotationlib.Format.VALUE)

Evaluate an [annotationlib.ForwardRef](https://docs.python.org/3/library/annotationlib.html#annotationlib.ForwardRef) as a [type hint](https://docs.python.org/3/glossary.html#term-type-hint).

This is similar to calling [annotationlib.ForwardRef.evaluate()](https://docs.python.org/3/library/annotationlib.html#annotationlib.ForwardRef.evaluate), but unlike that method, evaluate_forward_ref() also recursively evaluates forward references nested within the type hint.
