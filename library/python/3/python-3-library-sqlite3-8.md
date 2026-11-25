---
title: "sqlite3 — DB-API 2.0 interface for SQLite databases: Connection objects   class sqlite3.Connection (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sqlite3.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sqlite3 — DB-API 2.0 interface for SQLite databases: Connection objects   class sqlite3.Connection (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-library-sqlite3.md
  - by-subject/python/3/python-3-library-sqlite3-7.md
  - by-subject/python/3/python-3-library-sqlite3-9.md
---

# sqlite3 — DB-API 2.0 interface for SQLite databases

> Source: https://docs.python.org/3/library/sqlite3.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sqlite3 — DB-API 2.0 interface for SQLite databases: Connection objects   class sqlite3.Connection (cont. 1).

## Connection objects   class sqlite3.Connection (cont. 1)

Commit any pending transaction to the database. If autocommit is True, or there is no open transaction, this method does nothing. If autocommit is False, a new transaction is implicitly opened if a pending transaction was committed by this method.    rollback()

Roll back to the start of any pending transaction. If autocommit is True, or there is no open transaction, this method does nothing. If autocommit is False, a new transaction is implicitly opened if a pending transaction was rolled back by this method.    close()

Close the database connection. If autocommit is False, any pending transaction is implicitly rolled back. If autocommit is True or LEGACY_TRANSACTION_CONTROL, no implicit transaction control is executed. Make sure to commit() before closing to avoid losing pending changes.    execute(sql, parameters=(), /)

Create a new Cursor object and call execute() on it with the given sql and parameters. Return the new cursor object.    executemany(sql, parameters, /)

Create a new Cursor object and call executemany() on it with the given sql and parameters. Return the new cursor object.    executescript(sql_script, /)

Create a new Cursor object and call executescript() on it with the given sql_script. Return the new cursor object.    create_function(name, narg, func, /, *, deterministic=False)

## Connection objects   class sqlite3.Connection (cont. 2)

Create or remove a user-defined SQL function.  Parameters:
- name ([str](https://docs.python.org/3/builtins/stdtypes.html#str)) – The name of the SQL function.
- narg ([int](https://docs.python.org/3/builtins/functions.html#int)) – The number of arguments the SQL function can accept. If -1, it may take any number of arguments.
- func ([callback](https://docs.python.org/3/glossary.html#term-callback) | None) – A [callable](https://docs.python.org/3/glossary.html#term-callable) that is called when the SQL function is invoked. The callable must return a type natively supported by SQLite. Set to None to remove an existing SQL function.
- deterministic ([bool](https://docs.python.org/3/builtins/functions.html#bool)) – If True, the created SQL function is marked as [deterministic](https://sqlite.org/deterministic.html), which allows SQLite to perform additional optimizations.

Changed in version 3.8: Added the deterministic parameter.

Changed in version 3.15: The first three parameters are now positional-only.

Example:

```
>>> import hashlib
>>> def md5sum(t):
...     return hashlib.md5(t).hexdigest()
>>> con = sqlite3.connect(":memory:")
>>> con.create_function("md5", 1, md5sum)
>>> for row in con.execute("SELECT md5(?)", (b"foo",)):
...     print(row)
('acbd18db4cc2f85cedef654fccc4a4d8',)
>>> con.close()

```

     create_aggregate(name, n_arg, aggregate_class, /)

Create or remove a user-defined SQL aggregate function.  Parameters:
- name ([str](https://docs.python.org/3/builtins/stdtypes.html#str)) – The name of the SQL aggregate function.
- n_arg ([int](https://docs.python.org/3/builtins/functions.html#int)) – The number of arguments the SQL aggregate function can accept. If -1, it may take any number of arguments.
- aggregate_class ([class](https://docs.python.org/3/glossary.html#term-class) | None) –

A class must implement the following methods:
  - step(): Add a row to the aggregate.
  - finalize(): Return the final result of the aggregate as a type natively supported by SQLite.

The number of arguments that the step() method must accept is controlled by n_arg.
