---
title: "csv — CSV file reading and writing: Module contents (cont. 7)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/csv.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use csv — CSV file reading and writing: Module contents (cont. 7)."
relates_to:
  - by-subject/python/3/python-3-library-csv.md
  - by-subject/python/3/python-3-library-csv-4.md
  - by-subject/python/3/python-3-library-csv-6.md
---

# csv — CSV file reading and writing

> Source: https://docs.python.org/3/library/csv.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use csv — CSV file reading and writing: Module contents (cont. 7).

## Module contents (cont. 7)

Some numeric types, such as [bool](https://docs.python.org/3/builtins/functions.html#bool), [Fraction](https://docs.python.org/3/library/fractions.html#fractions.Fraction), or [IntEnum](by-subject/python/3/python-3-library-enum.md), have a string representation that cannot be converted to [float](https://docs.python.org/3/builtins/functions.html#float). They cannot be read in the QUOTE_NONNUMERIC and QUOTE_STRINGS modes.     csv.QUOTE_NONE

Instructs writer objects to never quote fields. When the current delimiter, quotechar, escapechar, '\r', '\n' or any of the characters in lineterminator occurs in output data it is preceded by the current escapechar character. If escapechar is not set, the writer will raise Error if any characters that require escaping are encountered. Set quotechar to None to prevent its escaping.

Instructs reader objects to perform no special processing of quote characters.    csv.QUOTE_NOTNULL

Instructs writer objects to quote all fields which are not None. This is similar to QUOTE_ALL, except that if a field value is None an empty (unquoted) string is written.

Instructs reader objects to interpret an empty (unquoted) field as None and to otherwise behave as QUOTE_ALL.

Added in version 3.12.     csv.QUOTE_STRINGS

Instructs writer objects to always place quotes around fields which are strings. This is similar to QUOTE_NONNUMERIC, except that if a field value is None an empty (unquoted) string is written.

Instructs reader objects to interpret an empty (unquoted) string as None and to otherwise behave as QUOTE_NONNUMERIC.

Added in version 3.12.

The csv module defines the following exception:   exception csv.Error

Raised by any of the functions when an error is detected.

## Dialects and formatting parameters

To make it easier to specify the format of input and output records, specific formatting parameters are grouped together into dialects. A dialect is a subclass of the Dialect class containing various attributes describing the format of the CSV file. When creating reader or writer objects, the programmer can specify a string or a subclass of the Dialect class as the dialect parameter. In addition to, or instead of, the dialect parameter, the programmer can also specify individual formatting parameters, which have the same names as the attributes defined below for the Dialect class.

Dialects support the following attributes:   Dialect.delimiter

A one-character string used to separate fields. It defaults to ','.    Dialect.doublequote

Controls how instances of quotechar appearing inside a field should themselves be quoted. When [True](https://docs.python.org/3/builtins/constants.html#True), the character is doubled. When [False](https://docs.python.org/3/builtins/constants.html#False), the escapechar is used as a prefix to the quotechar. It defaults to True.

On output, if doublequote is [False](https://docs.python.org/3/builtins/constants.html#False) and no escapechar is set, Error is raised if a quotechar is found in a field.    Dialect.escapechar

A one-character string used by the writer to escape characters that require escaping:

- the delimiter, the quotechar, '\r', '\n' and any of the characters in lineterminator are escaped if quoting is set to QUOTE_NONE;
- the quotechar is escaped if doublequote is [False](https://docs.python.org/3/builtins/constants.html#False);
- the escapechar itself.

On reading, the escapechar removes any special meaning from the following character. It defaults to [None](https://docs.python.org/3/builtins/constants.html#None), which disables escaping.

Changed in version 3.10: Previously the escapechar itself was not escaped, which lost it on reading.

Changed in version 3.11: An empty escapechar is not allowed.     Dialect.lineterminator
