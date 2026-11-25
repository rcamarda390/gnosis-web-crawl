---
title: "sqlite3 — DB-API 2.0 interface for SQLite databases: SQLite and Python types"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sqlite3.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sqlite3 — DB-API 2.0 interface for SQLite databases: SQLite and Python types."
relates_to:
  - by-subject/python/3/python-3-library-sqlite3.md
  - by-subject/python/3/python-3-library-sqlite3-18.md
  - by-subject/python/3/python-3-library-sqlite3-20.md
---

# sqlite3 — DB-API 2.0 interface for SQLite databases

> Source: https://docs.python.org/3/library/sqlite3.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sqlite3 — DB-API 2.0 interface for SQLite databases: SQLite and Python types.

## SQLite and Python types

SQLite natively supports the following types: NULL, INTEGER, REAL, TEXT, BLOB.

The following Python types can thus be sent to SQLite without any problem:

|  Python type |   SQLite type |
|  None |   NULL |
|  [int](https://docs.python.org/3/builtins/functions.html#int) |   INTEGER |
|  [float](https://docs.python.org/3/builtins/functions.html#float) |   REAL |
|  [str](https://docs.python.org/3/builtins/stdtypes.html#str) |   TEXT |
|  [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes) |   BLOB |

This is how SQLite types are converted to Python types by default:

|  SQLite type |   Python type |
|  NULL |   None |
|  INTEGER |   [int](https://docs.python.org/3/builtins/functions.html#int) |
|  REAL |   [float](https://docs.python.org/3/builtins/functions.html#float) |
|  TEXT |   depends on text_factory, [str](https://docs.python.org/3/builtins/stdtypes.html#str) by default |
|  BLOB |   [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes) |

The type system of the sqlite3 module is extensible in two ways: you can store additional Python types in an SQLite database via object adapters, and you can let the sqlite3 module convert SQLite types to Python types via converters.

## Default adapters and converters (deprecated)

Note

The default adapters and converters are deprecated as of Python 3.12. Instead, use the Adapter and converter recipes and tailor them to your needs.

The deprecated default adapters and converters consist of:
- An adapter for [datetime.date](by-subject/python/3/python-3-library-datetime.md) objects to [strings](https://docs.python.org/3/builtins/stdtypes.html#str) in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format.
- An adapter for [datetime.datetime](by-subject/python/3/python-3-library-datetime.md) objects to strings in ISO 8601 format.
- A converter for declared “date” types to [datetime.date](by-subject/python/3/python-3-library-datetime.md) objects.
- A converter for declared “timestamp” types to [datetime.datetime](by-subject/python/3/python-3-library-datetime.md) objects. Fractional parts will be truncated to 6 digits (microsecond precision).

Note

The default “timestamp” converter ignores UTC offsets in the database and always returns a naive [datetime.datetime](by-subject/python/3/python-3-library-datetime.md) object. To preserve UTC offsets in timestamps, either leave converters disabled, or register an offset-aware converter with register_converter().

Deprecated since version 3.12.

## Command-line interface

The sqlite3 module can be invoked as a script, using the interpreter’s [-m](by-subject/python/3/python-3-using-cmdline.md) switch, in order to provide a simple SQLite shell. The argument signature is as follows:

```
python -m sqlite3 [-h] [-v] [filename] [sql]

```

Type .quit or CTRL-D to exit the shell.   -h, --help

Print CLI help.    -v, --version

Print underlying SQLite library version.

Added in version 3.12.
