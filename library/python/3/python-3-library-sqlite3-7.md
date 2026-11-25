---
title: "sqlite3 — DB-API 2.0 interface for SQLite databases: Module constants   sqlite3.LEGACY_TRANSACTION_CONTROL (cont. 2)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sqlite3.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sqlite3 — DB-API 2.0 interface for SQLite databases: Module constants   sqlite3.LEGACY_TRANSACTION_CONTROL (cont. 2)."
relates_to:
  - by-subject/python/3/python-3-library-sqlite3.md
  - by-subject/python/3/python-3-library-sqlite3-6.md
  - by-subject/python/3/python-3-library-sqlite3-8.md
---

# sqlite3 — DB-API 2.0 interface for SQLite databases

> Source: https://docs.python.org/3/library/sqlite3.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sqlite3 — DB-API 2.0 interface for SQLite databases: Module constants   sqlite3.LEGACY_TRANSACTION_CONTROL (cont. 2).

## Module constants   sqlite3.LEGACY_TRANSACTION_CONTROL (cont. 2)

The mappings from SQLite threading modes to DB-API 2.0 threadsafety levels are as follows:

|  SQLite threading mode |   [threadsafety](https://peps.python.org/pep-0249/#threadsafety) |   [SQLITE_THREADSAFE](https://sqlite.org/compile.html#threadsafe) |   DB-API 2.0 meaning |
|  single-thread |   0 |   0 |   Threads may not share the module |
|  multi-thread |   1 |   2 |   Threads may share the module, but not connections |
|  serialized |   3 |   1 |   Threads may share the module, connections and cursors |

Changed in version 3.11: Set threadsafety dynamically instead of hard-coding it to 1.     sqlite3.SQLITE_DBCONFIG_DEFENSIVE  sqlite3.SQLITE_DBCONFIG_DQS_DDL  sqlite3.SQLITE_DBCONFIG_DQS_DML  sqlite3.SQLITE_DBCONFIG_ENABLE_FKEY  sqlite3.SQLITE_DBCONFIG_ENABLE_FTS3_TOKENIZER  sqlite3.SQLITE_DBCONFIG_ENABLE_LOAD_EXTENSION  sqlite3.SQLITE_DBCONFIG_ENABLE_QPSG  sqlite3.SQLITE_DBCONFIG_ENABLE_TRIGGER  sqlite3.SQLITE_DBCONFIG_ENABLE_VIEW  sqlite3.SQLITE_DBCONFIG_LEGACY_ALTER_TABLE  sqlite3.SQLITE_DBCONFIG_LEGACY_FILE_FORMAT  sqlite3.SQLITE_DBCONFIG_NO_CKPT_ON_CLOSE  sqlite3.SQLITE_DBCONFIG_RESET_DATABASE  sqlite3.SQLITE_DBCONFIG_TRIGGER_EQP  sqlite3.SQLITE_DBCONFIG_TRUSTED_SCHEMA  sqlite3.SQLITE_DBCONFIG_WRITABLE_SCHEMA

These constants are used for the Connection.setconfig() and getconfig() methods.

The availability of these constants varies depending on the version of SQLite Python was compiled with.

Added in version 3.12.

See also  [https://www.sqlite.org/c3ref/c_dbconfig_defensive.html](https://www.sqlite.org/c3ref/c_dbconfig_defensive.html)

SQLite docs: Database Connection Configuration Options

Deprecated since version 3.12, removed in version 3.14: The version and version_info constants.

## Connection objects   class sqlite3.Connection

Each open SQLite database is represented by a Connection object, which is created using sqlite3.connect(). Their main purpose is creating Cursor objects, and Transaction control.

See also
- How to use connection shortcut methods
- How to use the connection context manager

Changed in version 3.13: A [ResourceWarning](https://docs.python.org/3/builtins/exceptions.html#ResourceWarning) is emitted if close() is not called before a Connection object is deleted.

An SQLite database connection has the following attributes and methods:   cursor(factory=Cursor)

Create and return a Cursor object. The cursor method accepts a single optional parameter factory. If supplied, this must be a [callable](https://docs.python.org/3/glossary.html#term-callable) returning an instance of Cursor or its subclasses.    blobopen(table, column, rowid, /, *, readonly=False, name='main')

Open a Blob handle to an existing BLOB.  Parameters:
- table ([str](https://docs.python.org/3/builtins/stdtypes.html#str)) – The name of the table where the blob is located.
- column ([str](https://docs.python.org/3/builtins/stdtypes.html#str)) – The name of the column where the blob is located.
- rowid ([int](https://docs.python.org/3/builtins/functions.html#int)) – The row id where the blob is located.
- readonly ([bool](https://docs.python.org/3/builtins/functions.html#bool)) – Set to True if the blob should be opened without write permissions. Defaults to False.
- name ([str](https://docs.python.org/3/builtins/stdtypes.html#str)) – The name of the database where the blob is located. Defaults to "main".   Raises:

OperationalError – When trying to open a blob in a WITHOUT ROWID table.  Return type:

Blob

Note

The blob size cannot be changed using the Blob class. Use the SQL function zeroblob to create a blob with a fixed size.

Added in version 3.11.     commit()
