---
title: "json — JSON encoder and decoder: Basic Usage   json.dump(obj, fp, *, skipkeys=False, ensure_ascii=True, check_circular=T"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/json.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use json — JSON encoder and decoder: Basic Usage   json.dump(obj, fp, *, skipkeys=False, ensure_ascii=True, check_circular=T."
relates_to:
  - by-subject/python/3/python-3-library-json.md
  - by-subject/python/3/python-3-library-json-2.md
  - by-subject/python/3/python-3-library-json-4.md
---

# json — JSON encoder and decoder

> Source: https://docs.python.org/3/library/json.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use json — JSON encoder and decoder: Basic Usage   json.dump(obj, fp, *, skipkeys=False, ensure_ascii=True, check_circular=T.

## Basic Usage   json.dump(obj, fp, *, skipkeys=False, ensure_ascii=True, check_circular=True, allow_nan=True, cls=None, indent=None, separators=None, default=None, sort_keys=False, **kw) (cont. 2)

- cls (a JSONEncoder subclass) – If set, a custom JSON encoder with the default() method overridden, for serializing into custom datatypes. If None (the default), JSONEncoder is used.
- indent ([int](https://docs.python.org/3/builtins/functions.html#int) | [str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)) – If a positive integer or string, JSON array elements and object members will be pretty-printed with that indent level. A positive integer indents that many spaces per level; a string (such as "\t") is used to indent each level. If zero, negative, or "" (the empty string), only newlines are inserted. If None (the default), no newlines are inserted.
- separators ([tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple) | [None](https://docs.python.org/3/builtins/constants.html#None)) – A two-tuple: (item_separator, key_separator). If None (the default), separators defaults to (', ', ': ') if indent is None, and (',', ': ') otherwise. For the most compact JSON, specify (',', ':') to eliminate whitespace.
- default ([callable](https://docs.python.org/3/glossary.html#term-callable) | None) – A function that is called for objects that can’t otherwise be serialized. It should return a JSON encodable version of the object or raise a [TypeError](https://docs.python.org/3/builtins/exceptions.html#TypeError). If None (the default), TypeError is raised.
- sort_keys ([bool](https://docs.python.org/3/builtins/functions.html#bool)) – If True, dictionaries will be outputted sorted by key. Default False.

Note

Keys in key/value pairs of JSON are always of the type [str](https://docs.python.org/3/builtins/stdtypes.html#str). When a dictionary is converted into JSON, all the keys of the dictionary are converted to strings. As a result of this, if a dictionary is converted into JSON and then back into a dictionary, the dictionary may not equal the original one. That is, loads(dumps(x)) != x if x has non-string keys. sort_keys sorts the keys before they are converted to strings, so numeric keys are sorted by value, not by their string representation.

## Basic Usage   json.dump(obj, fp, *, skipkeys=False, ensure_ascii=True, check_circular=True, allow_nan=True, cls=None, indent=None, separators=None, default=None, sort_keys=False, **kw) (cont. 3)

Changed in version 3.2: Allow strings for indent in addition to integers.

Changed in version 3.4: Use (',', ': ') as default if indent is not None.

Changed in version 3.6: All optional parameters are now [keyword-only](https://docs.python.org/3/glossary.html#keyword-only-parameter).     json.dumps(obj, *, skipkeys=False, ensure_ascii=True, check_circular=True, allow_nan=True, cls=None, indent=None, separators=None, default=None, sort_keys=False, **kw)

Serialize obj to a JSON formatted [str](https://docs.python.org/3/builtins/stdtypes.html#str) using this conversion table. The arguments have the same meaning as in dump().    json.load(fp, *, cls=None, object_hook=None, parse_float=None, parse_int=None, parse_constant=None, object_pairs_hook=None, array_hook=None, **kw)
