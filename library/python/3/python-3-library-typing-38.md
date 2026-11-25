---
title: "typing — Support for type hints: Deprecated aliases (cont. 4)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/typing.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use typing — Support for type hints: Deprecated aliases (cont. 4)."
relates_to:
  - by-subject/python/3/python-3-library-typing.md
  - by-subject/python/3/python-3-library-typing-37.md
  - by-subject/python/3/python-3-library-typing-39.md
---

# typing — Support for type hints

> Source: https://docs.python.org/3/library/typing.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use typing — Support for type hints: Deprecated aliases (cont. 4).

## Deprecated aliases (cont. 4)

#### Aliases to container ABCs in collections.abc   class typing.AbstractSet(Collection[T_co])

Deprecated alias to [collections.abc.Set](https://docs.python.org/3/library/collections.abc.html#collections.abc.Set).

Deprecated since version 3.9: [collections.abc.Set](https://docs.python.org/3/library/collections.abc.html#collections.abc.Set) now supports subscripting ([]). See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).     class typing.ByteString(Sequence[int])

Deprecated alias to [collections.abc.ByteString](https://docs.python.org/3/library/collections.abc.html#collections.abc.ByteString).

Use isinstance(obj, collections.abc.Buffer) to test if obj implements the [buffer protocol](https://docs.python.org/3/c-api/buffer.html#bufferobjects) at runtime. For use in type annotations, either use [Buffer](https://docs.python.org/3/library/collections.abc.html#collections.abc.Buffer) or a union that explicitly specifies the types your code supports (e.g., bytes | bytearray | memoryview).

ByteString was originally intended to be an abstract class that would serve as a supertype of both [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes) and [bytearray](https://docs.python.org/3/builtins/stdtypes.html#bytearray). However, since the ABC never had any methods, knowing that an object was an instance of ByteString never actually told you anything useful about the object. Other common buffer types such as [memoryview](https://docs.python.org/3/builtins/stdtypes.html#memoryview) were also never understood as subtypes of ByteString (either at runtime or by static type checkers).

See [PEP 688](https://peps.python.org/pep-0688/#current-options) for more details.

Deprecated since version 3.9, will be removed in version 3.17.     class typing.Collection(Sized, Iterable[T_co], Container[T_co])

Deprecated alias to [collections.abc.Collection](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection).

Added in version 3.6.

## Deprecated aliases (cont. 5)

Deprecated since version 3.9: [collections.abc.Collection](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection) now supports subscripting ([]). See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).     class typing.Container(Generic[T_co])

Deprecated alias to [collections.abc.Container](https://docs.python.org/3/library/collections.abc.html#collections.abc.Container).

Deprecated since version 3.9: [collections.abc.Container](https://docs.python.org/3/library/collections.abc.html#collections.abc.Container) now supports subscripting ([]). See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).     class typing.ItemsView(MappingView, AbstractSet[tuple[KT_co, VT_co] ])

Deprecated alias to [collections.abc.ItemsView](https://docs.python.org/3/library/collections.abc.html#collections.abc.ItemsView).

Deprecated since version 3.9: [collections.abc.ItemsView](https://docs.python.org/3/library/collections.abc.html#collections.abc.ItemsView) now supports subscripting ([]). See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).     class typing.KeysView(MappingView, AbstractSet[KT_co])

Deprecated alias to [collections.abc.KeysView](https://docs.python.org/3/library/collections.abc.html#collections.abc.KeysView).

Deprecated since version 3.9: [collections.abc.KeysView](https://docs.python.org/3/library/collections.abc.html#collections.abc.KeysView) now supports subscripting ([]). See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).     class typing.Mapping(Collection[KT], Generic[KT, VT_co])

Deprecated alias to [collections.abc.Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping).

Deprecated since version 3.9: [collections.abc.Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping) now supports subscripting ([]). See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).     class typing.MappingView(Sized)
