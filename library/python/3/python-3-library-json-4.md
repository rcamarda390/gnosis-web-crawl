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
  - by-subject/python/3/python-3-library-json-3.md
  - by-subject/python/3/python-3-library-json-5.md
---

# json — JSON encoder and decoder

> Source: https://docs.python.org/3/library/json.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use json — JSON encoder and decoder: Basic Usage   json.dump(obj, fp, *, skipkeys=False, ensure_ascii=True, check_circular=T.

## Basic Usage   json.dump(obj, fp, *, skipkeys=False, ensure_ascii=True, check_circular=True, allow_nan=True, cls=None, indent=None, separators=None, default=None, sort_keys=False, **kw) (cont. 4)

Deserialize fp to a Python object using the JSON-to-Python conversion table.  Parameters:
- fp ([file-like object](https://docs.python.org/3/glossary.html#term-file-like-object)) – A .read()-supporting [text file](https://docs.python.org/3/glossary.html#term-text-file) or [binary file](https://docs.python.org/3/glossary.html#term-binary-file) containing the JSON document to be deserialized.
- cls (a JSONDecoder subclass) – If set, a custom JSON decoder. Additional keyword arguments to load() will be passed to the constructor of cls. If None (the default), JSONDecoder is used.
- object_hook ([callable](https://docs.python.org/3/glossary.html#term-callable) | None) – If set, a function that is called with the result of any JSON object literal decoded (a [dict](https://docs.python.org/3/builtins/stdtypes.html#dict)). The return value of this function will be used instead of the dict. This feature can be used to implement custom decoders, for example [JSON-RPC](https://www.jsonrpc.org) class hinting. Default None.
- object_pairs_hook ([callable](https://docs.python.org/3/glossary.html#term-callable) | None) – If set, a function that is called with the result of any JSON object literal decoded with an ordered list of pairs. The return value of this function will be used instead of the [dict](https://docs.python.org/3/builtins/stdtypes.html#dict). This feature can be used to implement custom decoders. If object_hook is also set, object_pairs_hook takes priority. Default None.
- array_hook ([callable](https://docs.python.org/3/glossary.html#term-callable) | None) – If set, a function that is called with the result of any JSON array literal decoded as a Python list. The return value of this function will be used instead of the [list](https://docs.python.org/3/builtins/stdtypes.html#list). This feature can be used to implement custom decoders. Default None.

## Basic Usage   json.dump(obj, fp, *, skipkeys=False, ensure_ascii=True, check_circular=True, allow_nan=True, cls=None, indent=None, separators=None, default=None, sort_keys=False, **kw) (cont. 5)

- parse_float ([callable](https://docs.python.org/3/glossary.html#term-callable) | None) – If set, a function that is called with the string of every JSON float to be decoded. If None (the default), it is equivalent to float(num_str). This can be used to parse JSON floats into custom datatypes, for example [decimal.Decimal](by-subject/python/3/python-3-library-decimal.md).
- parse_int ([callable](https://docs.python.org/3/glossary.html#term-callable) | None) – If set, a function that is called with the string of every JSON int to be decoded. If None (the default), it is equivalent to int(num_str). This can be used to parse JSON integers into custom datatypes, for example [float](https://docs.python.org/3/builtins/functions.html#float).
- parse_constant ([callable](https://docs.python.org/3/glossary.html#term-callable) | None) – If set, a function that is called with one of the following strings: '-Infinity', 'Infinity', or 'NaN'. This can be used to raise an exception if invalid JSON numbers are encountered. Default None.   Raises:
- JSONDecodeError – When the data being deserialized is not a valid JSON document.
- [UnicodeDecodeError](https://docs.python.org/3/builtins/exceptions.html#UnicodeDecodeError) – When the data being deserialized does not contain UTF-8, UTF-16 or UTF-32 encoded data.

Changed in version 3.1:
- Added the optional object_pairs_hook parameter.
- parse_constant doesn’t get called on ‘null’, ‘true’, ‘false’ anymore.

Changed in version 3.6:
- All optional parameters are now [keyword-only](https://docs.python.org/3/glossary.html#keyword-only-parameter).
- fp can now be a [binary file](https://docs.python.org/3/glossary.html#term-binary-file). The input encoding should be UTF-8, UTF-16 or UTF-32.

Changed in version 3.11: The default parse_int of [int()](https://docs.python.org/3/builtins/functions.html#int) now limits the maximum length of the integer string via the interpreter’s [integer string conversion length limitation](https://docs.python.org/3/builtins/stdtypes.html#int-max-str-digits) to help avoid denial of service attacks.
