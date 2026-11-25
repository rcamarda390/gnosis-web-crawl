---
title: "sqlite3 — DB-API 2.0 interface for SQLite databases: Cursor objects (cont. 3)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sqlite3.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sqlite3 — DB-API 2.0 interface for SQLite databases: Cursor objects (cont. 3)."
relates_to:
  - by-subject/python/3/python-3-library-sqlite3.md
  - by-subject/python/3/python-3-library-sqlite3-15.md
  - by-subject/python/3/python-3-library-sqlite3-17.md
---

# sqlite3 — DB-API 2.0 interface for SQLite databases

> Source: https://docs.python.org/3/library/sqlite3.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sqlite3 — DB-API 2.0 interface for SQLite databases: Cursor objects (cont. 3).

## Cursor objects (cont. 3)

Return all (remaining) rows of a query result as a [list](https://docs.python.org/3/builtins/stdtypes.html#list). Return an empty list if no rows are available. Note that the arraysize attribute can affect the performance of this operation.    close()

Close the cursor now (rather than whenever __del__ is called).

The cursor will be unusable from this point forward; a ProgrammingError exception will be raised if any operation is attempted with the cursor.    setinputsizes(sizes, /)

Required by the DB-API. Does nothing in sqlite3.    setoutputsize(size, column=None, /)

Required by the DB-API. Does nothing in sqlite3.    arraysize

Read/write attribute that controls the number of rows returned by fetchmany(). The default value is 1 which means a single row would be fetched per call.

Changed in version 3.15: Negative values are rejected by raising [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError).     connection

Read-only attribute that provides the SQLite database Connection belonging to the cursor. A Cursor object created by calling con.cursor() will have a connection attribute that refers to con:

```
>>> con = sqlite3.connect(":memory:")
>>> cur = con.cursor()
>>> cur.connection == con
True
>>> con.close()

```

     description

Read-only attribute that provides the column names of the last query. To remain compatible with the Python DB API, it returns a 7-tuple for each column where the last six items of each tuple are None.

It is set for SELECT statements without any matching rows as well.    lastrowid

## Cursor objects (cont. 4)

Read-only attribute that provides the row id of the last inserted row. It is only updated after successful INSERT or REPLACE statements using the execute() method. For other statements, after executemany() or executescript(), or if the insertion failed, the value of lastrowid is left unchanged. The initial value of lastrowid is None.

Note

Inserts into WITHOUT ROWID tables are not recorded.

Changed in version 3.6: Added support for the REPLACE statement.     rowcount

Read-only attribute that provides the number of modified rows for INSERT, UPDATE, DELETE, and REPLACE statements; is -1 for other statements, including CTE queries. It is only updated by the execute() and executemany() methods, after the statement has run to completion. This means that any resulting rows must be fetched in order for rowcount to be updated.    row_factory

Control how a row fetched from this Cursor is represented. If None, a row is represented as a [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple). Can be set to the included sqlite3.Row; or a [callable](https://docs.python.org/3/glossary.html#term-callable) that accepts two arguments, a Cursor object and the tuple of row values, and returns a custom object representing an SQLite row.

Defaults to what Connection.row_factory was set to when the Cursor was created. Assigning to this attribute does not affect Connection.row_factory of the parent connection.

See How to create and use row factories for more details.

Changed in version 3.15: Deleting the row_factory attribute is no longer allowed.
