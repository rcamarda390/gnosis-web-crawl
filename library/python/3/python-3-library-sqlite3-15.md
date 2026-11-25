---
title: "sqlite3 — DB-API 2.0 interface for SQLite databases: Cursor objects (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sqlite3.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sqlite3 — DB-API 2.0 interface for SQLite databases: Cursor objects (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-library-sqlite3.md
  - by-subject/python/3/python-3-library-sqlite3-14.md
  - by-subject/python/3/python-3-library-sqlite3-16.md
---

# sqlite3 — DB-API 2.0 interface for SQLite databases

> Source: https://docs.python.org/3/library/sqlite3.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sqlite3 — DB-API 2.0 interface for SQLite databases: Cursor objects (cont. 1).

## Cursor objects (cont. 1)

Changed in version 3.14: ProgrammingError is emitted if named placeholders are used and parameters is a sequence instead of a [dict](https://docs.python.org/3/builtins/stdtypes.html#dict).

Use executescript() to execute multiple SQL statements.    executemany(sql, parameters, /)

For every item in parameters, repeatedly execute the parameterized DML SQL statement sql.

Uses the same implicit transaction handling as execute().  Parameters:
- sql ([str](https://docs.python.org/3/builtins/stdtypes.html#str)) – A single SQL DML statement.
- parameters ([iterable](https://docs.python.org/3/glossary.html#term-iterable)) – An iterable of parameters to bind with the placeholders in sql. See How to use placeholders to bind values in SQL queries.   Raises:

ProgrammingError – When sql contains more than one SQL statement or is not a DML statement, When named placeholders are used and the items in parameters are sequences instead of [dict](https://docs.python.org/3/builtins/stdtypes.html#dict)s.

Example:

```
rows = [
    ("row1",),
    ("row2",),
]
# cur is an sqlite3.Cursor object
cur.executemany("INSERT INTO data VALUES(?)", rows)

```

Note

Any resulting rows are discarded, including DML statements with [RETURNING clauses](https://www.sqlite.org/lang_returning.html).

Changed in version 3.14: ProgrammingError is emitted if named placeholders are used and the items in parameters are sequences instead of [dict](https://docs.python.org/3/builtins/stdtypes.html#dict)s.     executescript(sql_script, /)

## Cursor objects (cont. 2)

Execute the SQL statements in sql_script. If the autocommit is LEGACY_TRANSACTION_CONTROL and there is a pending transaction, an implicit COMMIT statement is executed first. No other implicit transaction control is performed; any transaction control must be added to sql_script.

sql_script must be a [string](https://docs.python.org/3/builtins/stdtypes.html#str).

Example:

```
# cur is an sqlite3.Cursor object
cur.executescript("""
    BEGIN;
    CREATE TABLE person(firstname, lastname, age);
    CREATE TABLE book(title, author, published);
    CREATE TABLE publisher(name, address);
    COMMIT;
""")

```

     fetchone()

If row_factory is None, return the next row query result set as a [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple). Else, pass it to the row factory and return its result. Return None if no more data is available.    fetchmany(size=cursor.arraysize)

Return the next set of rows of a query result as a [list](https://docs.python.org/3/builtins/stdtypes.html#list). Return an empty list if no more rows are available.

The number of rows to fetch per call is specified by the size parameter. If size is not given, arraysize determines the number of rows to be fetched. If fewer than size rows are available, as many rows as are available are returned.

Note there are performance considerations involved with the size parameter. For optimal performance, it is usually best to use the arraysize attribute. If the size parameter is used, then it is best for it to retain the same value from one fetchmany() call to the next.

Changed in version 3.15: Negative size values are rejected by raising [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError).     fetchall()
