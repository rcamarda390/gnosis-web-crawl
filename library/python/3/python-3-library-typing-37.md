---
title: "typing — Support for type hints: Deprecated aliases (cont. 2)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/typing.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use typing — Support for type hints: Deprecated aliases (cont. 2)."
relates_to:
  - by-subject/python/3/python-3-library-typing.md
  - by-subject/python/3/python-3-library-typing-36.md
  - by-subject/python/3/python-3-library-typing-38.md
---

# typing — Support for type hints

> Source: https://docs.python.org/3/library/typing.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use typing — Support for type hints: Deprecated aliases (cont. 2).

## Deprecated aliases (cont. 2)

Deprecated alias to [type](https://docs.python.org/3/builtins/functions.html#type).

See The type of class objects for details on using [type](https://docs.python.org/3/builtins/functions.html#type) or typing.Type in type annotations.

Added in version 3.5.2.

Deprecated since version 3.9: [builtins.type](https://docs.python.org/3/builtins/functions.html#type) now supports subscripting ([]). See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).

#### Aliases to types in collections   class typing.DefaultDict(collections.defaultdict, MutableMapping[KT, VT])

Deprecated alias to [collections.defaultdict](by-subject/python/3/python-3-library-collections.md).

Added in version 3.5.2.

Deprecated since version 3.9: [collections.defaultdict](by-subject/python/3/python-3-library-collections.md) now supports subscripting ([]). See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).     class typing.OrderedDict(collections.OrderedDict, MutableMapping[KT, VT])

Deprecated alias to [collections.OrderedDict](by-subject/python/3/python-3-library-collections.md).

Added in version 3.7.2.

Deprecated since version 3.9: [collections.OrderedDict](by-subject/python/3/python-3-library-collections.md) now supports subscripting ([]). See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).     class typing.ChainMap(collections.ChainMap, MutableMapping[KT, VT])

Deprecated alias to [collections.ChainMap](by-subject/python/3/python-3-library-collections.md).

Added in version 3.6.1.

Deprecated since version 3.9: [collections.ChainMap](by-subject/python/3/python-3-library-collections.md) now supports subscripting ([]). See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).     class typing.Counter(collections.Counter, Dict[T, int])

Deprecated alias to [collections.Counter](by-subject/python/3/python-3-library-collections.md).

Added in version 3.6.1.

## Deprecated aliases (cont. 3)

Deprecated since version 3.9: [collections.Counter](by-subject/python/3/python-3-library-collections.md) now supports subscripting ([]). See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).     class typing.Deque(deque, MutableSequence[T])

Deprecated alias to [collections.deque](by-subject/python/3/python-3-library-collections.md).

Added in version 3.6.1.

Deprecated since version 3.9: [collections.deque](by-subject/python/3/python-3-library-collections.md) now supports subscripting ([]). See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).

#### Aliases to other concrete types   class typing.Pattern  class typing.Match

Deprecated aliases corresponding to the return types from [re.compile()](by-subject/python/3/python-3-library-re.md) and [re.search()](by-subject/python/3/python-3-library-re.md).

These types (and the corresponding functions) are generic over AnyStr. Pattern can be specialised as Pattern[str] or Pattern[bytes]; Match can be specialised as Match[str] or Match[bytes].

Deprecated since version 3.9: Classes Pattern and Match from [re](by-subject/python/3/python-3-library-re.md) now support []. See [PEP 585](https://peps.python.org/pep-0585/) and [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).     class typing.Text

Deprecated alias for [str](https://docs.python.org/3/builtins/stdtypes.html#str).

Text is provided to supply a forward compatible path for Python 2 code: in Python 2, Text is an alias for unicode.

Use Text to indicate that a value must contain a unicode string in a manner that is compatible with both Python 2 and Python 3:

```
def add_unicode_checkmark(text: Text) -> Text:
    return text + u' \u2713'

```

Added in version 3.5.2.

Deprecated since version 3.11: Python 2 is no longer supported, and most type checkers also no longer support type checking Python 2 code. Removal of the alias is not currently planned, but users are encouraged to use [str](https://docs.python.org/3/builtins/stdtypes.html#str) instead of Text.
