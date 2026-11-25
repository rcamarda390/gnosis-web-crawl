---
title: "json — JSON encoder and decoder: json — JSON encoder and decoder (continued 2)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/json.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use json — JSON encoder and decoder: json — JSON encoder and decoder (continued 2)."
relates_to:
  - by-subject/python/3/python-3-library-json.md
  - by-subject/python/3/python-3-library-json-3.md
---

# json — JSON encoder and decoder

> Source: https://docs.python.org/3/library/json.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use json — JSON encoder and decoder: json — JSON encoder and decoder (continued 2).

## json — JSON encoder and decoder (continued 2)

```
$ echo '{"json":"obj"}' | python -m json
{
    "json": "obj"
}
$ echo '{1.2:3.4}' | python -m json
Expecting property name enclosed in double quotes: line 1 column 2 (char 1)

```

See Command-line interface for detailed documentation.

Note

JSON is a subset of [YAML](https://yaml.org/) 1.2. The JSON produced by this module’s default settings (in particular, the default separators value) is also a subset of YAML 1.0 and 1.1. This module can thus also be used as a YAML serializer.

Note

This module’s encoders and decoders preserve input and output order by default. Order is only lost if the underlying containers are unordered.

## Basic Usage   json.dump(obj, fp, *, skipkeys=False, ensure_ascii=True, check_circular=True, allow_nan=True, cls=None, indent=None, separators=None, default=None, sort_keys=False, **kw)

Serialize obj as a JSON formatted stream to fp (a .write()-supporting [file-like object](https://docs.python.org/3/glossary.html#term-file-like-object)) using this Python-to-JSON conversion table.

Note

## Basic Usage   json.dump(obj, fp, *, skipkeys=False, ensure_ascii=True, check_circular=True, allow_nan=True, cls=None, indent=None, separators=None, default=None, sort_keys=False, **kw) (cont. 1)

Unlike [pickle](https://docs.python.org/3/library/pickle.html#module-pickle) and [marshal](https://docs.python.org/3/library/marshal.html#module-marshal), JSON is not a framed protocol, so trying to serialize multiple objects with repeated calls to dump() using the same fp will result in an invalid JSON file.   Parameters:
- obj ([object](https://docs.python.org/3/builtins/functions.html#object)) – The Python object to be serialized.
- fp ([file-like object](https://docs.python.org/3/glossary.html#term-file-like-object)) – The file-like object obj will be serialized to. The json module always produces [str](https://docs.python.org/3/builtins/stdtypes.html#str) objects, not [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes) objects, therefore fp.write() must support str input.
- skipkeys ([bool](https://docs.python.org/3/builtins/functions.html#bool)) – If True, keys that are not of a basic type ([str](https://docs.python.org/3/builtins/stdtypes.html#str), [int](https://docs.python.org/3/builtins/functions.html#int), [float](https://docs.python.org/3/builtins/functions.html#float), bool, None) will be skipped instead of raising a [TypeError](https://docs.python.org/3/builtins/exceptions.html#TypeError). Default False.
- ensure_ascii ([bool](https://docs.python.org/3/builtins/functions.html#bool)) – If True (the default), the output is guaranteed to have all incoming non-ASCII and non-printable characters escaped. If False, all characters will be outputted as-is, except for the characters that must be escaped: quotation mark, reverse solidus, and the control characters U+0000 through U+001F.
- check_circular ([bool](https://docs.python.org/3/builtins/functions.html#bool)) – If False, the circular reference check for container types is skipped and a circular reference will result in a [RecursionError](https://docs.python.org/3/builtins/exceptions.html#RecursionError) (or worse). Default True.
- allow_nan ([bool](https://docs.python.org/3/builtins/functions.html#bool)) – If False, serialization of out-of-range [float](https://docs.python.org/3/builtins/functions.html#float) values (nan, inf, -inf) will result in a [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError), in strict compliance with the JSON specification. If True (the default), their JavaScript equivalents (NaN, Infinity, -Infinity) are used.
