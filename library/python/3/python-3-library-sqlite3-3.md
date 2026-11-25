---
title: "sqlite3 — DB-API 2.0 interface for SQLite databases: Tutorial (cont. 3)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sqlite3.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sqlite3 — DB-API 2.0 interface for SQLite databases: Tutorial (cont. 3)."
relates_to:
  - by-subject/python/3/python-3-library-sqlite3.md
  - by-subject/python/3/python-3-library-sqlite3-2.md
  - by-subject/python/3/python-3-library-sqlite3-4.md
---

# sqlite3 — DB-API 2.0 interface for SQLite databases

> Source: https://docs.python.org/3/library/sqlite3.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sqlite3 — DB-API 2.0 interface for SQLite databases: Tutorial (cont. 3).

## Tutorial (cont. 3)

See also
- How-to guides for further reading:
  - How to use placeholders to bind values in SQL queries
  - How to adapt custom Python types to SQLite values
  - How to convert SQLite values to custom Python types
  - How to use the connection context manager
  - How to create and use row factories
- Explanation for in-depth background on transaction control.

## Module functions   sqlite3.connect(database, *, timeout=5.0, detect_types=0, isolation_level='DEFERRED', check_same_thread=True, factory=sqlite3.Connection, cached_statements=128, uri=False, autocommit=sqlite3.LEGACY_TRANSACTION_CONTROL)

Open a connection to an SQLite database.  Parameters:
- database ([path-like object](https://docs.python.org/3/glossary.html#term-path-like-object)) – The path to the database file to be opened. You can pass ":memory:" to create an [SQLite database existing only in memory](https://sqlite.org/inmemorydb.html), and open a connection to it.
- timeout ([float](https://docs.python.org/3/builtins/functions.html#float)) – How many seconds the connection should wait before raising an OperationalError when a table is locked. If another connection opens a transaction to modify a table, that table will be locked until the transaction is committed. Default five seconds.
- detect_types ([int](https://docs.python.org/3/builtins/functions.html#int)) – Control whether and how data types not natively supported by SQLite are looked up to be converted to Python types, using the converters registered with register_converter(). Set it to any combination (using |, bitwise or) of PARSE_DECLTYPES and PARSE_COLNAMES to enable this. Column names take precedence over declared types if both flags are set. By default (0), type detection is disabled.
- isolation_level ([str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)) – Control legacy transaction handling behaviour. See Connection.isolation_level and Transaction control via the isolation_level attribute for more information. Can be "DEFERRED" (default), "EXCLUSIVE" or "IMMEDIATE"; or None to disable opening transactions implicitly. Has no effect unless Connection.autocommit is set to LEGACY_TRANSACTION_CONTROL (the default).
