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
  - by-subject/python/3/python-3-library-json-4.md
  - by-subject/python/3/python-3-library-json-6.md
---

# json — JSON encoder and decoder

> Source: https://docs.python.org/3/library/json.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use json — JSON encoder and decoder: Basic Usage   json.dump(obj, fp, *, skipkeys=False, ensure_ascii=True, check_circular=T.

## Basic Usage   json.dump(obj, fp, *, skipkeys=False, ensure_ascii=True, check_circular=True, allow_nan=True, cls=None, indent=None, separators=None, default=None, sort_keys=False, **kw) (cont. 6)

Changed in version 3.15: Added the optional array_hook parameter.     json.loads(s, *, cls=None, object_hook=None, parse_float=None, parse_int=None, parse_constant=None, object_pairs_hook=None, array_hook=None, **kw)

Identical to load(), but instead of a file-like object, deserialize s (a [str](https://docs.python.org/3/builtins/stdtypes.html#str), [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes) or [bytearray](https://docs.python.org/3/builtins/stdtypes.html#bytearray) instance containing a JSON document) to a Python object using this conversion table.

Changed in version 3.6: s can now be of type [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes) or [bytearray](https://docs.python.org/3/builtins/stdtypes.html#bytearray). The input encoding should be UTF-8, UTF-16 or UTF-32.

Changed in version 3.9: The keyword argument encoding has been removed.

## Encoders and Decoders   class json.JSONDecoder(*, object_hook=None, parse_float=None, parse_int=None, parse_constant=None, strict=True, object_pairs_hook=None, array_hook=None)

Simple JSON decoder.

Performs the following translations in decoding by default:

|  JSON |   Python |
|  object |   dict |
|  array |   list |
|  string |   str |
|  number (int) |   int |
|  number (real) |   float |
|  true |   True |
|  false |   False |
|  null |   None |

It also understands NaN, Infinity, and -Infinity as their corresponding float values, which is outside the JSON spec.

object_hook is an optional function that will be called with the result of every JSON object decoded and its return value will be used in place of the given [dict](https://docs.python.org/3/builtins/stdtypes.html#dict). This can be used to provide custom deserializations (e.g. to support [JSON-RPC](https://www.jsonrpc.org) class hinting).

object_pairs_hook is an optional function that will be called with the result of every JSON object decoded with an ordered list of pairs. The return value of object_pairs_hook will be used instead of the [dict](https://docs.python.org/3/builtins/stdtypes.html#dict). This feature can be used to implement custom decoders. If object_hook is also defined, the object_pairs_hook takes priority.

Changed in version 3.1: Added support for object_pairs_hook.

array_hook is an optional function that will be called with the result of every JSON array decoded as a list. The return value of array_hook will be used instead of the [list](https://docs.python.org/3/builtins/stdtypes.html#list). This feature can be used to implement custom decoders.

Changed in version 3.15: Added support for array_hook.

parse_float is an optional function that will be called with the string of every JSON float to be decoded. By default, this is equivalent to float(num_str). This can be used to use another datatype or parser for JSON floats (e.g. [decimal.Decimal](by-subject/python/3/python-3-library-decimal.md)).
