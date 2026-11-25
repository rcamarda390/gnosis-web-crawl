---
title: "typing — Support for type hints: Deprecated aliases (cont. 10)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/typing.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use typing — Support for type hints: Deprecated aliases (cont. 10)."
relates_to:
  - by-subject/python/3/python-3-library-typing.md
  - by-subject/python/3/python-3-library-typing-40.md
  - by-subject/python/3/python-3-library-typing-42.md
---

# typing — Support for type hints

> Source: https://docs.python.org/3/library/typing.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use typing — Support for type hints: Deprecated aliases (cont. 10).

## Deprecated aliases (cont. 10)

Deprecated since version 3.9: [collections.abc.Generator](https://docs.python.org/3/library/collections.abc.html#collections.abc.Generator) now supports subscripting ([]). See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).

Changed in version 3.13: Default values for the send and return types were added.     class typing.Hashable

Deprecated alias to [collections.abc.Hashable](https://docs.python.org/3/library/collections.abc.html#collections.abc.Hashable).

Deprecated since version 3.12: Use [collections.abc.Hashable](https://docs.python.org/3/library/collections.abc.html#collections.abc.Hashable) directly instead.     class typing.Reversible(Iterable[T_co])

Deprecated alias to [collections.abc.Reversible](https://docs.python.org/3/library/collections.abc.html#collections.abc.Reversible).

Deprecated since version 3.9: [collections.abc.Reversible](https://docs.python.org/3/library/collections.abc.html#collections.abc.Reversible) now supports subscripting ([]). See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).     class typing.Sized

Deprecated alias to [collections.abc.Sized](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sized).

Deprecated since version 3.12: Use [collections.abc.Sized](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sized) directly instead.

#### Aliases to contextlib ABCs   class typing.ContextManager(Generic[T_co, ExitT_co])

Deprecated alias to [contextlib.AbstractContextManager](by-subject/python/3/python-3-library-contextlib.md).

The first type parameter, T_co, represents the type returned by the [__enter__()](https://docs.python.org/3/reference/datamodel.html#object.__enter__) method. The optional second type parameter, ExitT_co, which defaults to bool | None, represents the type returned by the [__exit__()](https://docs.python.org/3/reference/datamodel.html#object.__exit__) method.

Added in version 3.5.4.

## Deprecated aliases (cont. 11)

Deprecated since version 3.9: [contextlib.AbstractContextManager](by-subject/python/3/python-3-library-contextlib.md) now supports subscripting ([]). See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).

Changed in version 3.13: Added the optional second type parameter, ExitT_co.     class typing.AsyncContextManager(Generic[T_co, AExitT_co])

Deprecated alias to [contextlib.AbstractAsyncContextManager](by-subject/python/3/python-3-library-contextlib.md).

The first type parameter, T_co, represents the type returned by the [__aenter__()](https://docs.python.org/3/reference/datamodel.html#object.__aenter__) method. The optional second type parameter, AExitT_co, which defaults to bool | None, represents the type returned by the [__aexit__()](https://docs.python.org/3/reference/datamodel.html#object.__aexit__) method.

Added in version 3.6.2.

Deprecated since version 3.9: [contextlib.AbstractAsyncContextManager](by-subject/python/3/python-3-library-contextlib.md) now supports subscripting ([]). See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).

Changed in version 3.13: Added the optional second type parameter, AExitT_co.
