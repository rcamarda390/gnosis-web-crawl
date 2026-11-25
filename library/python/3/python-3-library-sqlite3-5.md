---
title: "sqlite3 — DB-API 2.0 interface for SQLite databases: Module functions   sqlite3.connect(database, *, timeout=5.0, detect"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sqlite3.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sqlite3 — DB-API 2.0 interface for SQLite databases: Module functions   sqlite3.connect(database, *, timeout=5.0, detect."
relates_to:
  - by-subject/python/3/python-3-library-sqlite3.md
  - by-subject/python/3/python-3-library-sqlite3-4.md
  - by-subject/python/3/python-3-library-sqlite3-6.md
---

# sqlite3 — DB-API 2.0 interface for SQLite databases

> Source: https://docs.python.org/3/library/sqlite3.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sqlite3 — DB-API 2.0 interface for SQLite databases: Module functions   sqlite3.connect(database, *, timeout=5.0, detect.

## Module functions   sqlite3.connect(database, *, timeout=5.0, detect_types=0, isolation_level='DEFERRED', check_same_thread=True, factory=sqlite3.Connection, cached_statements=128, uri=False, autocommit=sqlite3.LEGACY_TRANSACTION_CONTROL) (cont. 2)

Changed in version 3.7: database can now also be a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object), not only a string.

Changed in version 3.10: Added the sqlite3.connect/handle auditing event.

Changed in version 3.12: Added the autocommit parameter.

Changed in version 3.15: All parameters except database are now keyword-only.     sqlite3.complete_statement(statement)

Return True if the string statement appears to contain one or more complete SQL statements. No syntactic verification or parsing of any kind is performed, other than checking that there are no unclosed string literals and the statement is terminated by a semicolon.

For example:

```
>>> sqlite3.complete_statement("SELECT foo FROM bar;")
True
>>> sqlite3.complete_statement("SELECT foo")
False

```

This function may be useful during command-line input to determine if the entered text seems to form a complete SQL statement, or if additional input is needed before calling execute().

See runsource() in [Lib/sqlite3/__main__.py](https://github.com/python/cpython/tree/3.15/Lib/sqlite3/__main__.py) for real-world use.    sqlite3.enable_callback_tracebacks(flag, /)

Enable or disable callback tracebacks. By default you will not get any tracebacks in user-defined functions, aggregates, converters, authorizer callbacks etc. If you want to debug them, you can call this function with flag set to True. Afterwards, you will get tracebacks from callbacks on [sys.stderr](by-subject/python/3/python-3-library-sys.md). Use False to disable the feature again.

Note

Errors in user-defined function callbacks are logged as unraisable exceptions. Use an [unraisable hook handler](by-subject/python/3/python-3-library-sys.md) for introspection of the failed callback.     sqlite3.register_adapter(type, adapter, /)

## Module functions   sqlite3.connect(database, *, timeout=5.0, detect_types=0, isolation_level='DEFERRED', check_same_thread=True, factory=sqlite3.Connection, cached_statements=128, uri=False, autocommit=sqlite3.LEGACY_TRANSACTION_CONTROL) (cont. 3)

Register an adapter [callable](https://docs.python.org/3/glossary.html#term-callable) to adapt the Python type type into an SQLite type. The adapter is called with a Python object of type type as its sole argument, and must return a value of a type that SQLite natively understands.    sqlite3.register_converter(typename, converter, /)

Register the converter [callable](https://docs.python.org/3/glossary.html#term-callable) to convert SQLite objects of type typename into a Python object of a specific type. The converter is invoked for all SQLite values of type typename; it is passed a [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes) object and should return an object of the desired Python type. Consult the parameter detect_types of connect() for information regarding how type detection works.

Note: typename and the name of the type in your query are matched case-insensitively.
