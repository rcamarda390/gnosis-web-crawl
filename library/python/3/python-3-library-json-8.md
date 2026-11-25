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
  - by-subject/python/3/python-3-library-json-7.md
  - by-subject/python/3/python-3-library-json-9.md
---

# json — JSON encoder and decoder

> Source: https://docs.python.org/3/library/json.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use json — JSON encoder and decoder: Encoders and Decoders   class json.JSONDecoder(*, object_hook=None, parse_float=None, p.

## Encoders and Decoders   class json.JSONDecoder(*, object_hook=None, parse_float=None, parse_int=None, parse_constant=None, strict=True, object_pairs_hook=None, array_hook=None) (cont. 3)

If indent is a non-negative integer or string, then JSON array elements and object members will be pretty-printed with that indent level. An indent level of 0, negative, or "" will only insert newlines. None (the default) selects the most compact representation. Using a positive integer indent indents that many spaces per level. If indent is a string (such as "\t"), that string is used to indent each level.

Changed in version 3.2: Allow strings for indent in addition to integers.

If specified, separators should be an (item_separator, key_separator) tuple. The default is (', ', ': ') if indent is None and (',', ': ') otherwise. To get the most compact JSON representation, you should specify (',', ':') to eliminate whitespace.

Changed in version 3.4: Use (',', ': ') as default if indent is not None.

If specified, default should be a function that gets called for objects that can’t otherwise be serialized. It should return a JSON encodable version of the object or raise a [TypeError](https://docs.python.org/3/builtins/exceptions.html#TypeError). If not specified, TypeError is raised.

Changed in version 3.6: All parameters are now [keyword-only](https://docs.python.org/3/glossary.html#keyword-only-parameter).    default(o)

Implement this method in a subclass such that it returns a serializable object for o, or calls the base implementation (to raise a [TypeError](https://docs.python.org/3/builtins/exceptions.html#TypeError)).

For example, to support arbitrary iterators, you could implement default() like this:

```
def default(self, o):
   try:
       iterable = iter(o)
   except TypeError:
       pass
   else:
       return list(iterable)
   # Let the base class default method raise the TypeError
   return super().default(o)

```

     encode(o)

Return a JSON string representation of a Python data structure, o. For example:

```
>>> json.JSONEncoder().encode({"foo": ["bar", "baz"]})
'{"foo": ["bar", "baz"]}'

```

     iterencode(o)

Encode the given object, o, and yield each string representation as available. For example:

## Encoders and Decoders   class json.JSONDecoder(*, object_hook=None, parse_float=None, parse_int=None, parse_constant=None, strict=True, object_pairs_hook=None, array_hook=None) (cont. 4)

```
for chunk in json.JSONEncoder().iterencode(bigobject):
    mysocket.write(chunk)

```

## Exceptions   exception json.JSONDecodeError(msg, doc, pos)

Subclass of [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) with the following additional attributes:   msg

The unformatted error message.    doc

The JSON document being parsed.    pos

The start index of doc where parsing failed.    lineno

The line corresponding to pos.    colno

The column corresponding to pos.

Added in version 3.5.

## Standard Compliance and Interoperability

The JSON format is specified by [RFC 7159](https://datatracker.ietf.org/doc/html/rfc7159.html) and by [ECMA-404](https://ecma-international.org/publications-and-standards/standards/ecma-404/). This section details this module’s level of compliance with the RFC. For simplicity, JSONEncoder and JSONDecoder subclasses, and parameters other than those explicitly mentioned, are not considered.

This module does not comply with the RFC in a strict fashion, implementing some extensions that are valid JavaScript but not valid JSON. In particular:
- Infinite and NaN number values are accepted and output;
- Repeated names within an object are accepted, and only the value of the last name-value pair is used.

Since the RFC permits RFC-compliant parsers to accept input texts that are not RFC-compliant, this module’s deserializer is technically RFC-compliant under default settings.
