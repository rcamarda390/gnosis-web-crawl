---
title: "sqlite3 — DB-API 2.0 interface for SQLite databases: Module constants   sqlite3.LEGACY_TRANSACTION_CONTROL"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sqlite3.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sqlite3 — DB-API 2.0 interface for SQLite databases: Module constants   sqlite3.LEGACY_TRANSACTION_CONTROL."
relates_to:
  - by-subject/python/3/python-3-library-sqlite3.md
  - by-subject/python/3/python-3-library-sqlite3-5.md
  - by-subject/python/3/python-3-library-sqlite3-7.md
---

# sqlite3 — DB-API 2.0 interface for SQLite databases

> Source: https://docs.python.org/3/library/sqlite3.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sqlite3 — DB-API 2.0 interface for SQLite databases: Module constants   sqlite3.LEGACY_TRANSACTION_CONTROL.

## Module constants   sqlite3.LEGACY_TRANSACTION_CONTROL

Set autocommit to this constant to select old style (pre-Python 3.12) transaction control behaviour. See Transaction control via the isolation_level attribute for more information.    sqlite3.PARSE_DECLTYPES

Pass this flag value to the detect_types parameter of connect() to look up a converter function using the declared types for each column. The types are declared when the database table is created. sqlite3 will look up a converter function using the first word of the declared type as the converter dictionary key. For example:

```
CREATE TABLE test(
   i integer primary key,  ! will look up a converter named "integer"
   p point,                ! will look up a converter named "point"
   n number(10)            ! will look up a converter named "number"
 )

```

This flag may be combined with PARSE_COLNAMES using the | (bitwise or) operator.

Note

Generated fields (for example MAX(p)) are returned as [str](https://docs.python.org/3/builtins/stdtypes.html#str). Use PARSE_COLNAMES to enforce types for such queries.     sqlite3.PARSE_COLNAMES

Pass this flag value to the detect_types parameter of connect() to look up a converter function by using the type name, parsed from the query column name, as the converter dictionary key. The query column name must be wrapped in double quotes (") and the type name must be wrapped in square brackets ([]).

```
SELECT MAX(p) as "p [point]" FROM test;  ! will look up converter "point"

```

This flag may be combined with PARSE_DECLTYPES using the | (bitwise or) operator.    sqlite3.SQLITE_OK  sqlite3.SQLITE_DENY  sqlite3.SQLITE_IGNORE

## Module constants   sqlite3.LEGACY_TRANSACTION_CONTROL (cont. 1)

Flags that should be returned by the authorizer_callback [callable](https://docs.python.org/3/glossary.html#term-callable) passed to Connection.set_authorizer(), to indicate whether:
- Access is allowed (SQLITE_OK),
- The SQL statement should be aborted with an error (SQLITE_DENY)
- The column should be treated as a NULL value (SQLITE_IGNORE)     sqlite3.apilevel

String constant stating the supported DB-API level. Required by the DB-API. Hard-coded to "2.0".    sqlite3.paramstyle

String constant stating the type of parameter marker formatting expected by the sqlite3 module. Required by the DB-API. Hard-coded to "qmark".

Note

The named DB-API parameter style is also supported.     sqlite3.sqlite_version

Version number of the runtime SQLite library as a [string](https://docs.python.org/3/builtins/stdtypes.html#str).    sqlite3.sqlite_version_info

Version number of the runtime SQLite library as a [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple) of [integers](https://docs.python.org/3/builtins/functions.html#int).    sqlite3.SQLITE_KEYWORDS

A [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple) containing all SQLite keywords.

This constant is only available if Python was compiled with SQLite 3.24.0 or greater.

Added in version 3.15.     sqlite3.threadsafety

Integer constant required by the DB-API 2.0, stating the level of thread safety the sqlite3 module supports. This attribute is set based on the default [threading mode](https://sqlite.org/threadsafe.html) the underlying SQLite library is compiled with. The SQLite threading modes are:
1. Single-thread: In this mode, all mutexes are disabled and SQLite is unsafe to use in more than a single thread at once.
1. Multi-thread: In this mode, SQLite can be safely used by multiple threads provided that no single database connection is used simultaneously in two or more threads.
1. Serialized: In serialized mode, SQLite can be safely used by multiple threads with no restriction.
