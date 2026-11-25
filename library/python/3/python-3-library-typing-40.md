---
title: "typing — Support for type hints: Deprecated aliases (cont. 8)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/typing.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use typing — Support for type hints: Deprecated aliases (cont. 8)."
relates_to:
  - by-subject/python/3/python-3-library-typing.md
  - by-subject/python/3/python-3-library-typing-39.md
  - by-subject/python/3/python-3-library-typing-41.md
---

# typing — Support for type hints

> Source: https://docs.python.org/3/library/typing.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use typing — Support for type hints: Deprecated aliases (cont. 8).

## Deprecated aliases (cont. 8)

Deprecated since version 3.9: [collections.abc.AsyncGenerator](https://docs.python.org/3/library/collections.abc.html#collections.abc.AsyncGenerator) now supports subscripting ([]). See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).

Changed in version 3.13: The SendType parameter now has a default.     class typing.AsyncIterable(Generic[T_co])

Deprecated alias to [collections.abc.AsyncIterable](https://docs.python.org/3/library/collections.abc.html#collections.abc.AsyncIterable).

Added in version 3.5.2.

Deprecated since version 3.9: [collections.abc.AsyncIterable](https://docs.python.org/3/library/collections.abc.html#collections.abc.AsyncIterable) now supports subscripting ([]). See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).     class typing.AsyncIterator(AsyncIterable[T_co])

Deprecated alias to [collections.abc.AsyncIterator](https://docs.python.org/3/library/collections.abc.html#collections.abc.AsyncIterator).

Added in version 3.5.2.

Deprecated since version 3.9: [collections.abc.AsyncIterator](https://docs.python.org/3/library/collections.abc.html#collections.abc.AsyncIterator) now supports subscripting ([]). See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).     class typing.Awaitable(Generic[T_co])

Deprecated alias to [collections.abc.Awaitable](https://docs.python.org/3/library/collections.abc.html#collections.abc.Awaitable).

Added in version 3.5.2.

Deprecated since version 3.9: [collections.abc.Awaitable](https://docs.python.org/3/library/collections.abc.html#collections.abc.Awaitable) now supports subscripting ([]). See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).

#### Aliases to other ABCs in collections.abc   class typing.Iterable(Generic[T_co])

Deprecated alias to [collections.abc.Iterable](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable).

## Deprecated aliases (cont. 9)

Deprecated since version 3.9: [collections.abc.Iterable](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable) now supports subscripting ([]). See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).     class typing.Iterator(Iterable[T_co])

Deprecated alias to [collections.abc.Iterator](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterator).

Deprecated since version 3.9: [collections.abc.Iterator](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterator) now supports subscripting ([]). See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).     typing.Callable

Deprecated alias to [collections.abc.Callable](https://docs.python.org/3/library/collections.abc.html#collections.abc.Callable).

See Annotating callable objects for details on how to use [collections.abc.Callable](https://docs.python.org/3/library/collections.abc.html#collections.abc.Callable) and typing.Callable in type annotations.

Deprecated since version 3.9: [collections.abc.Callable](https://docs.python.org/3/library/collections.abc.html#collections.abc.Callable) now supports subscripting ([]). See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).

Changed in version 3.10: Callable now supports ParamSpec and Concatenate. See [PEP 612](https://peps.python.org/pep-0612/) for more details.     class typing.Generator(Iterator[YieldType], Generic[YieldType, SendType, ReturnType])

Deprecated alias to [collections.abc.Generator](https://docs.python.org/3/library/collections.abc.html#collections.abc.Generator).

See Annotating generators and coroutines for details on using [collections.abc.Generator](https://docs.python.org/3/library/collections.abc.html#collections.abc.Generator) and typing.Generator in type annotations.
