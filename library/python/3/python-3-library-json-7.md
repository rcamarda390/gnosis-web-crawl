---
title: "json — JSON encoder and decoder: Encoders and Decoders   class json.JSONDecoder(*, object_hook=None, parse_float=None, p"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/json.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use json — JSON encoder and decoder: Encoders and Decoders   class json.JSONDecoder(*, object_hook=None, parse_float=None, p."
relates_to:
  - by-subject/python/3/python-3-library-json.md
  - by-subject/python/3/python-3-library-json-6.md
  - by-subject/python/3/python-3-library-json-8.md
---

# json — JSON encoder and decoder

> Source: https://docs.python.org/3/library/json.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use json — JSON encoder and decoder: Encoders and Decoders   class json.JSONDecoder(*, object_hook=None, parse_float=None, p.

## Encoders and Decoders   class json.JSONDecoder(*, object_hook=None, parse_float=None, parse_int=None, parse_constant=None, strict=True, object_pairs_hook=None, array_hook=None) (cont. 2)

Changed in version 3.4: Added support for int- and float-derived Enum classes.

Changed in version 3.15: Added support for [frozendict](https://docs.python.org/3/builtins/stdtypes.html#frozendict).

To extend this to recognize other objects, subclass and implement a default() method with another method that returns a serializable object for o if possible, otherwise it should call the superclass implementation (to raise [TypeError](https://docs.python.org/3/builtins/exceptions.html#TypeError)).

If skipkeys is false (the default), a [TypeError](https://docs.python.org/3/builtins/exceptions.html#TypeError) will be raised when trying to encode keys that are not [str](https://docs.python.org/3/builtins/stdtypes.html#str), [int](https://docs.python.org/3/builtins/functions.html#int), [float](https://docs.python.org/3/builtins/functions.html#float), [bool](https://docs.python.org/3/builtins/functions.html#bool) or None. If skipkeys is true, such items are simply skipped.

If ensure_ascii is true (the default), the output is guaranteed to have all incoming non-ASCII and non-printable characters escaped. If ensure_ascii is false, all characters will be output as-is, except for the characters that must be escaped: quotation mark, reverse solidus, and the control characters U+0000 through U+001F.

If check_circular is true (the default), then lists, dicts, and custom encoded objects will be checked for circular references during encoding to prevent an infinite recursion (which would cause a [RecursionError](https://docs.python.org/3/builtins/exceptions.html#RecursionError)). Otherwise, no such check takes place.

If allow_nan is true (the default), then NaN, Infinity, and -Infinity will be encoded as such. This behavior is not JSON specification compliant, but is consistent with most JavaScript based encoders and decoders. Otherwise, it will be a [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) to encode such floats.

If sort_keys is true (default: False), then the output of dictionaries will be sorted by key; this is useful for regression tests to ensure that JSON serializations can be compared on a day-to-day basis.
