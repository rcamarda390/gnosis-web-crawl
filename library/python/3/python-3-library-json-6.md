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
  - by-subject/python/3/python-3-library-json-5.md
  - by-subject/python/3/python-3-library-json-7.md
---

# json — JSON encoder and decoder

> Source: https://docs.python.org/3/library/json.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use json — JSON encoder and decoder: Encoders and Decoders   class json.JSONDecoder(*, object_hook=None, parse_float=None, p.

## Encoders and Decoders   class json.JSONDecoder(*, object_hook=None, parse_float=None, parse_int=None, parse_constant=None, strict=True, object_pairs_hook=None, array_hook=None) (cont. 1)

parse_int is an optional function that will be called with the string of every JSON int to be decoded. By default, this is equivalent to int(num_str). This can be used to use another datatype or parser for JSON integers (e.g. [float](https://docs.python.org/3/builtins/functions.html#float)).

parse_constant is an optional function that will be called with one of the following strings: '-Infinity', 'Infinity', 'NaN'. This can be used to raise an exception if invalid JSON numbers are encountered.

If strict is false (True is the default), then control characters will be allowed inside strings. Control characters in this context are those with character codes in the 0–31 range, including '\t' (tab), '\n', '\r' and '\0'.

If the data being deserialized is not a valid JSON document, a JSONDecodeError will be raised.

Changed in version 3.6: All parameters are now [keyword-only](https://docs.python.org/3/glossary.html#keyword-only-parameter).    decode(s)

Return the Python representation of s (a [str](https://docs.python.org/3/builtins/stdtypes.html#str) instance containing a JSON document).

JSONDecodeError will be raised if the given JSON document is not valid.    raw_decode(s)

Decode a JSON document from s (a [str](https://docs.python.org/3/builtins/stdtypes.html#str) beginning with a JSON document) and return a 2-tuple of the Python representation and the index in s where the document ended.

This can be used to decode a JSON document from a string that may have extraneous data at the end.     class json.JSONEncoder(*, skipkeys=False, ensure_ascii=True, check_circular=True, allow_nan=True, sort_keys=False, indent=None, separators=None, default=None)

Extensible JSON encoder for Python data structures.

Supports the following objects and types by default:

|  Python |   JSON |
|  dict, frozendict |   object |
|  list, tuple |   array |
|  str |   string |
|  int, float, int- & float-derived Enums |   number |
|  True |   true |
|  False |   false |
|  None |   null |
