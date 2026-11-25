---
title: "sqlite3 — DB-API 2.0 interface for SQLite databases: Connection objects   class sqlite3.Connection (cont. 13)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sqlite3.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sqlite3 — DB-API 2.0 interface for SQLite databases: Connection objects   class sqlite3.Connection (cont. 13)."
relates_to:
  - by-subject/python/3/python-3-library-sqlite3.md
  - by-subject/python/3/python-3-library-sqlite3-13.md
  - by-subject/python/3/python-3-library-sqlite3-15.md
---

# sqlite3 — DB-API 2.0 interface for SQLite databases

> Source: https://docs.python.org/3/library/sqlite3.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sqlite3 — DB-API 2.0 interface for SQLite databases: Connection objects   class sqlite3.Connection (cont. 13).

## Connection objects   class sqlite3.Connection (cont. 13)

Controls the legacy transaction handling mode of sqlite3. If set to None, transactions are never implicitly opened. If set to one of "DEFERRED", "IMMEDIATE", or "EXCLUSIVE", corresponding to the underlying [SQLite transaction behaviour](https://www.sqlite.org/lang_transaction.html#deferred_immediate_and_exclusive_transactions), implicit transaction management is performed.

If not overridden by the isolation_level parameter of connect(), the default is "", which is an alias for "DEFERRED".

Note

Using autocommit to control transaction handling is recommended over using isolation_level. isolation_level has no effect unless autocommit is set to LEGACY_TRANSACTION_CONTROL (the default).     row_factory

The initial row_factory for Cursor objects created from this connection. Assigning to this attribute does not affect the row_factory of existing cursors belonging to this connection, only new ones. Is None by default, meaning each row is returned as a [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple).

See How to create and use row factories for more details.

Changed in version 3.15: Deleting the row_factory attribute is no longer allowed.     text_factory

A [callable](https://docs.python.org/3/glossary.html#term-callable) that accepts a [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes) parameter and returns a text representation of it. The callable is invoked for SQLite values with the TEXT data type. By default, this attribute is set to [str](https://docs.python.org/3/builtins/stdtypes.html#str).

See How to handle non-UTF-8 text encodings for more details.

Changed in version 3.15: Deleting the text_factory attribute is no longer allowed.     total_changes

## Connection objects   class sqlite3.Connection (cont. 14)

Return the total number of database rows that have been modified, inserted, or deleted since the database connection was opened.

## Cursor objects

A Cursor object represents a [database cursor](https://en.wikipedia.org/wiki/Cursor_(databases)) which is used to execute SQL statements, and manage the context of a fetch operation. Cursors are created using Connection.cursor(), or by using any of the connection shortcut methods.

Cursor objects are [iterators](https://docs.python.org/3/glossary.html#term-iterator), meaning that if you execute() a SELECT query, you can simply iterate over the cursor to fetch the resulting rows:

```
for row in cur.execute("SELECT t FROM data"):
    print(row)

```

     class sqlite3.Cursor

A Cursor instance has the following attributes and methods.   execute(sql, parameters=(), /)

Execute a single SQL statement, optionally binding Python values using placeholders.  Parameters:
- sql ([str](https://docs.python.org/3/builtins/stdtypes.html#str)) – A single SQL statement.
- parameters ([dict](https://docs.python.org/3/builtins/stdtypes.html#dict) | [sequence](https://docs.python.org/3/glossary.html#term-sequence)) – Python values to bind to placeholders in sql. A dict if named placeholders are used. A sequence if unnamed placeholders are used. See How to use placeholders to bind values in SQL queries.   Raises:

ProgrammingError – When sql contains more than one SQL statement. When named placeholders are used and parameters is a sequence instead of a [dict](https://docs.python.org/3/builtins/stdtypes.html#dict).

If autocommit is LEGACY_TRANSACTION_CONTROL, isolation_level is not None, sql is an INSERT, UPDATE, DELETE, or REPLACE statement, and there is no open transaction, a transaction is implicitly opened before executing sql.
