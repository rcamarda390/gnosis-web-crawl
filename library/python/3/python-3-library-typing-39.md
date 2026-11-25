---
title: "typing — Support for type hints: Deprecated aliases (cont. 6)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/typing.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use typing — Support for type hints: Deprecated aliases (cont. 6)."
relates_to:
  - by-subject/python/3/python-3-library-typing.md
  - by-subject/python/3/python-3-library-typing-38.md
  - by-subject/python/3/python-3-library-typing-40.md
---

# typing — Support for type hints

> Source: https://docs.python.org/3/library/typing.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use typing — Support for type hints: Deprecated aliases (cont. 6).

## Deprecated aliases (cont. 6)

Deprecated alias to [collections.abc.MappingView](https://docs.python.org/3/library/collections.abc.html#collections.abc.MappingView).

Deprecated since version 3.9: [collections.abc.MappingView](https://docs.python.org/3/library/collections.abc.html#collections.abc.MappingView) now supports subscripting ([]). See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).     class typing.MutableMapping(Mapping[KT, VT])

Deprecated alias to [collections.abc.MutableMapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.MutableMapping).

Deprecated since version 3.9: [collections.abc.MutableMapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.MutableMapping) now supports subscripting ([]). See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).     class typing.MutableSequence(Sequence[T])

Deprecated alias to [collections.abc.MutableSequence](https://docs.python.org/3/library/collections.abc.html#collections.abc.MutableSequence).

Deprecated since version 3.9: [collections.abc.MutableSequence](https://docs.python.org/3/library/collections.abc.html#collections.abc.MutableSequence) now supports subscripting ([]). See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).     class typing.MutableSet(AbstractSet[T])

Deprecated alias to [collections.abc.MutableSet](https://docs.python.org/3/library/collections.abc.html#collections.abc.MutableSet).

Deprecated since version 3.9: [collections.abc.MutableSet](https://docs.python.org/3/library/collections.abc.html#collections.abc.MutableSet) now supports subscripting ([]). See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).     class typing.Sequence(Reversible[T_co], Collection[T_co])

Deprecated alias to [collections.abc.Sequence](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence).

## Deprecated aliases (cont. 7)

Deprecated since version 3.9: [collections.abc.Sequence](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence) now supports subscripting ([]). See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).     class typing.ValuesView(MappingView, Collection[_VT_co])

Deprecated alias to [collections.abc.ValuesView](https://docs.python.org/3/library/collections.abc.html#collections.abc.ValuesView).

Deprecated since version 3.9: [collections.abc.ValuesView](https://docs.python.org/3/library/collections.abc.html#collections.abc.ValuesView) now supports subscripting ([]). See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).

#### Aliases to asynchronous ABCs in collections.abc   class typing.Coroutine(Awaitable[ReturnType], Generic[YieldType, SendType, ReturnType])

Deprecated alias to [collections.abc.Coroutine](https://docs.python.org/3/library/collections.abc.html#collections.abc.Coroutine).

See Annotating generators and coroutines for details on using [collections.abc.Coroutine](https://docs.python.org/3/library/collections.abc.html#collections.abc.Coroutine) and typing.Coroutine in type annotations.

Added in version 3.5.3.

Deprecated since version 3.9: [collections.abc.Coroutine](https://docs.python.org/3/library/collections.abc.html#collections.abc.Coroutine) now supports subscripting ([]). See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).     class typing.AsyncGenerator(AsyncIterator[YieldType], Generic[YieldType, SendType])

Deprecated alias to [collections.abc.AsyncGenerator](https://docs.python.org/3/library/collections.abc.html#collections.abc.AsyncGenerator).

See Annotating generators and coroutines for details on using [collections.abc.AsyncGenerator](https://docs.python.org/3/library/collections.abc.html#collections.abc.AsyncGenerator) and typing.AsyncGenerator in type annotations.

Added in version 3.6.1.
