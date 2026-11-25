---
title: "typing — Support for type hints: Deprecated aliases"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/typing.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use typing — Support for type hints: Deprecated aliases."
relates_to:
  - by-subject/python/3/python-3-library-typing.md
  - by-subject/python/3/python-3-library-typing-35.md
  - by-subject/python/3/python-3-library-typing-37.md
---

# typing — Support for type hints

> Source: https://docs.python.org/3/library/typing.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use typing — Support for type hints: Deprecated aliases.

## Deprecated aliases

This module defines several deprecated aliases to pre-existing standard library classes. These were originally included in the typing module in order to support parameterizing these generic classes using []. However, the aliases became redundant in Python 3.9 when the corresponding pre-existing classes were enhanced to support [] (see [PEP 585](https://peps.python.org/pep-0585/)).

The redundant types are deprecated as of Python 3.9. However, while the aliases may be removed at some point, removal of these aliases is not currently planned. As such, no deprecation warnings are currently issued by the interpreter for these aliases.

If at some point it is decided to remove these deprecated aliases, a deprecation warning will be issued by the interpreter for at least two releases prior to removal. The aliases are guaranteed to remain in the typing module without deprecation warnings until at least Python 3.14.

Type checkers are encouraged to flag uses of the deprecated types if the program they are checking targets a minimum Python version of 3.9 or newer.

#### Aliases to built-in types   class typing.Dict(dict, MutableMapping[KT, VT])

Deprecated alias to [dict](https://docs.python.org/3/builtins/stdtypes.html#dict).

Note that to annotate arguments, it is preferred to use an abstract collection type such as [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping) rather than to use [dict](https://docs.python.org/3/builtins/stdtypes.html#dict) or typing.Dict.

Deprecated since version 3.9: [builtins.dict](https://docs.python.org/3/builtins/stdtypes.html#dict) now supports subscripting ([]). See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).     class typing.List(list, MutableSequence[T])

Deprecated alias to [list](https://docs.python.org/3/builtins/stdtypes.html#list).

## Deprecated aliases (cont. 1)

Note that to annotate arguments, it is preferred to use an abstract collection type such as [Sequence](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence) or [Iterable](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable) rather than to use [list](https://docs.python.org/3/builtins/stdtypes.html#list) or typing.List.

Deprecated since version 3.9: [builtins.list](https://docs.python.org/3/builtins/stdtypes.html#list) now supports subscripting ([]). See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).     class typing.Set(set, MutableSet[T])

Deprecated alias to [builtins.set](https://docs.python.org/3/builtins/stdtypes.html#set).

Note that to annotate arguments, it is preferred to use an abstract collection type such as [collections.abc.Set](https://docs.python.org/3/library/collections.abc.html#collections.abc.Set) rather than to use [set](https://docs.python.org/3/builtins/stdtypes.html#set) or typing.Set.

Deprecated since version 3.9: [builtins.set](https://docs.python.org/3/builtins/stdtypes.html#set) now supports subscripting ([]). See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).     class typing.FrozenSet(frozenset, AbstractSet[T_co])

Deprecated alias to [builtins.frozenset](https://docs.python.org/3/builtins/stdtypes.html#frozenset).

Deprecated since version 3.9: [builtins.frozenset](https://docs.python.org/3/builtins/stdtypes.html#frozenset) now supports subscripting ([]). See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).     typing.Tuple

Deprecated alias for [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple).

[tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple) and Tuple are special-cased in the type system; see Annotating tuples for more details.

Deprecated since version 3.9: [builtins.tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple) now supports subscripting ([]). See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).     class typing.Type(Generic[CT_co])
