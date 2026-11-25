---
title: "sqlite3 — DB-API 2.0 interface for SQLite databases: Connection objects   class sqlite3.Connection (cont. 5)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sqlite3.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sqlite3 — DB-API 2.0 interface for SQLite databases: Connection objects   class sqlite3.Connection (cont. 5)."
relates_to:
  - by-subject/python/3/python-3-library-sqlite3.md
  - by-subject/python/3/python-3-library-sqlite3-9.md
  - by-subject/python/3/python-3-library-sqlite3-11.md
---

# sqlite3 — DB-API 2.0 interface for SQLite databases

> Source: https://docs.python.org/3/library/sqlite3.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sqlite3 — DB-API 2.0 interface for SQLite databases: Connection objects   class sqlite3.Connection (cont. 5).

## Connection objects   class sqlite3.Connection (cont. 5)

```
def collate_reverse(string1, string2):
    if string1 == string2:
        return 0
    elif string1 < string2:
        return 1
    else:
        return -1

con = sqlite3.connect(":memory:")
con.create_collation("reverse", collate_reverse)

cur = con.execute("CREATE TABLE test(x)")
cur.executemany("INSERT INTO test(x) VALUES(?)", [("a",), ("b",)])
cur.execute("SELECT x FROM test ORDER BY x COLLATE reverse")
for row in cur:
    print(row)
con.close()

```

Remove a collation function by setting callable to None.

Changed in version 3.11: The collation name can contain any Unicode character. Earlier, only ASCII characters were allowed.     interrupt()

Call this method from a different thread to abort any queries that might be executing on the connection. Aborted queries will raise an OperationalError.    set_authorizer(authorizer_callback, /)

Register [callable](https://docs.python.org/3/glossary.html#term-callable) authorizer_callback to be invoked for each attempt to access a column of a table in the database. The callback should return one of SQLITE_OK, SQLITE_DENY, or SQLITE_IGNORE to signal how access to the column should be handled by the underlying SQLite library.

The first argument to the callback signifies what kind of operation is to be authorized. The second and third argument will be arguments or None depending on the first argument. The 4th argument is the name of the database (“main”, “temp”, etc.) if applicable. The 5th argument is the name of the inner-most trigger or view that is responsible for the access attempt or None if this access attempt is directly from input SQL code.

Please consult the SQLite documentation about the possible values for the first argument and the meaning of the second and third argument depending on the first one. All necessary constants are available in the sqlite3 module.

Passing None as authorizer_callback will disable the authorizer.

## Connection objects   class sqlite3.Connection (cont. 6)

Changed in version 3.11: Added support for disabling the authorizer using None.

Changed in version 3.15: The only parameter is now positional-only.     set_progress_handler(progress_handler, /, n)

Register [callable](https://docs.python.org/3/glossary.html#term-callable) progress_handler to be invoked for every n instructions of the SQLite virtual machine. This is useful if you want to get called from SQLite during long-running operations, for example to update a GUI.

If you want to clear any previously installed progress handler, call the method with None for progress_handler.

Returning a non-zero value from the handler function will terminate the currently executing query and cause it to raise a DatabaseError exception.

Changed in version 3.15: The first parameter is now positional-only.     set_trace_callback(trace_callback, /)

Register [callable](https://docs.python.org/3/glossary.html#term-callable) trace_callback to be invoked for each SQL statement that is actually executed by the SQLite backend.

The only argument passed to the callback is the statement (as [str](https://docs.python.org/3/builtins/stdtypes.html#str)) that is being executed. The return value of the callback is ignored. Note that the backend does not only run statements passed to the Cursor.execute() methods. Other sources include the transaction management of the sqlite3 module and the execution of triggers defined in the current database.

Passing None as trace_callback will disable the trace callback.

Note

Exceptions raised in the trace callback are not propagated. As a development and debugging aid, use enable_callback_tracebacks() to enable printing tracebacks from exceptions raised in the trace callback.

Added in version 3.3.

Changed in version 3.15: The first parameter is now positional-only.     enable_load_extension(enabled, /)
