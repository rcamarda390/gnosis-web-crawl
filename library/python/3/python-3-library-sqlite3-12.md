---
title: "sqlite3 — DB-API 2.0 interface for SQLite databases: Connection objects   class sqlite3.Connection (cont. 9)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sqlite3.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sqlite3 — DB-API 2.0 interface for SQLite databases: Connection objects   class sqlite3.Connection (cont. 9)."
relates_to:
  - by-subject/python/3/python-3-library-sqlite3.md
  - by-subject/python/3/python-3-library-sqlite3-11.md
  - by-subject/python/3/python-3-library-sqlite3-13.md
---

# sqlite3 — DB-API 2.0 interface for SQLite databases

> Source: https://docs.python.org/3/library/sqlite3.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sqlite3 — DB-API 2.0 interface for SQLite databases: Connection objects   class sqlite3.Connection (cont. 9).

## Connection objects   class sqlite3.Connection (cont. 9)

Works even if the database is being accessed by other clients or concurrently by the same connection.  Parameters:
- target (Connection) – The database connection to save the backup to.
- pages ([int](https://docs.python.org/3/builtins/functions.html#int)) – The number of pages to copy at a time. If equal to or less than 0, the entire database is copied in a single step. Defaults to -1.
- progress ([callback](https://docs.python.org/3/glossary.html#term-callback) | None) – If set to a [callable](https://docs.python.org/3/glossary.html#term-callable), it is invoked with three integer arguments for every backup iteration: the status of the last iteration, the remaining number of pages still to be copied, and the total number of pages. Defaults to None.
- name ([str](https://docs.python.org/3/builtins/stdtypes.html#str)) – The name of the database to back up. Either "main" (the default) for the main database, "temp" for the temporary database, or the name of a custom database as attached using the ATTACH DATABASE SQL statement.
- sleep ([float](https://docs.python.org/3/builtins/functions.html#float)) – The number of seconds to sleep between successive attempts to back up remaining pages.

Example 1, copy an existing database into another:

```
def progress(status, remaining, total):
    print(f'Copied {total-remaining} of {total} pages...')

src = sqlite3.connect('example.db')
dst = sqlite3.connect('backup.db')
with dst:
    src.backup(dst, pages=1, progress=progress)
dst.close()
src.close()

```

Example 2, copy an existing database into a transient copy:

```
src = sqlite3.connect('example.db')
dst = sqlite3.connect(':memory:')
src.backup(dst)
dst.close()
src.close()

```

Added in version 3.7.

See also

How to handle non-UTF-8 text encodings     getlimit(category, /)

Get a connection runtime limit.  Parameters:

category ([int](https://docs.python.org/3/builtins/functions.html#int)) – The [SQLite limit category](https://www.sqlite.org/c3ref/c_limit_attached.html) to be queried.  Return type:

[int](https://docs.python.org/3/builtins/functions.html#int)  Raises:

## Connection objects   class sqlite3.Connection (cont. 10)

ProgrammingError – If category is not recognised by the underlying SQLite library.

Example, query the maximum length of an SQL statement for Connection con (the default is 1000000000):

```
>>> con.getlimit(sqlite3.SQLITE_LIMIT_SQL_LENGTH)
1000000000

```

Added in version 3.11.     setlimit(category, limit, /)

Set a connection runtime limit. Attempts to increase a limit above its hard upper bound are silently truncated to the hard upper bound. Regardless of whether or not the limit was changed, the prior value of the limit is returned.  Parameters:
- category ([int](https://docs.python.org/3/builtins/functions.html#int)) – The [SQLite limit category](https://www.sqlite.org/c3ref/c_limit_attached.html) to be set.
- limit ([int](https://docs.python.org/3/builtins/functions.html#int)) – The value of the new limit. If negative, the current limit is unchanged.   Return type:

[int](https://docs.python.org/3/builtins/functions.html#int)  Raises:

ProgrammingError – If category is not recognised by the underlying SQLite library.

Example, limit the number of attached databases to 1 for Connection con (the default limit is 10):

```
>>> con.setlimit(sqlite3.SQLITE_LIMIT_ATTACHED, 1)
10
>>> con.getlimit(sqlite3.SQLITE_LIMIT_ATTACHED)
1

```

Added in version 3.11.     getconfig(op, /)

Query a boolean connection configuration option.  Parameters:

op ([int](https://docs.python.org/3/builtins/functions.html#int)) – A SQLITE_DBCONFIG code.  Return type:

[bool](https://docs.python.org/3/builtins/functions.html#bool)

Added in version 3.12.     setconfig(op, enable=True, /)

Set a boolean connection configuration option.  Parameters:
- op ([int](https://docs.python.org/3/builtins/functions.html#int)) – A SQLITE_DBCONFIG code.
- enable ([bool](https://docs.python.org/3/builtins/functions.html#bool)) – True if the configuration option should be enabled (default); False if it should be disabled.

Added in version 3.12.     serialize(*, name='main')
