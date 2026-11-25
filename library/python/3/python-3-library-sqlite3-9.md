---
title: "sqlite3 — DB-API 2.0 interface for SQLite databases: Connection objects   class sqlite3.Connection (cont. 3)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sqlite3.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sqlite3 — DB-API 2.0 interface for SQLite databases: Connection objects   class sqlite3.Connection (cont. 3)."
relates_to:
  - by-subject/python/3/python-3-library-sqlite3.md
  - by-subject/python/3/python-3-library-sqlite3-8.md
  - by-subject/python/3/python-3-library-sqlite3-10.md
---

# sqlite3 — DB-API 2.0 interface for SQLite databases

> Source: https://docs.python.org/3/library/sqlite3.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sqlite3 — DB-API 2.0 interface for SQLite databases: Connection objects   class sqlite3.Connection (cont. 3).

## Connection objects   class sqlite3.Connection (cont. 3)

Set to None to remove an existing SQL aggregate function.

Changed in version 3.15: All three parameters are now positional-only.

Example:

```
class MySum:
    def __init__(self):
        self.count = 0

    def step(self, value):
        self.count += value

    def finalize(self):
        return self.count

con = sqlite3.connect(":memory:")
con.create_aggregate("mysum", 1, MySum)
cur = con.execute("CREATE TABLE test(i)")
cur.execute("INSERT INTO test(i) VALUES(1)")
cur.execute("INSERT INTO test(i) VALUES(2)")
cur.execute("SELECT mysum(i) FROM test")
print(cur.fetchone()[0])

con.close()

```

     create_window_function(name, num_params, aggregate_class, /)

Create or remove a user-defined aggregate window function.  Parameters:
- name ([str](https://docs.python.org/3/builtins/stdtypes.html#str)) – The name of the SQL aggregate window function to create or remove.
- num_params ([int](https://docs.python.org/3/builtins/functions.html#int)) – The number of arguments the SQL aggregate window function can accept. If -1, it may take any number of arguments.
- aggregate_class ([class](https://docs.python.org/3/glossary.html#term-class) | None) –

A class that must implement the following methods:
  - step(): Add a row to the current window.
  - value(): Return the current value of the aggregate.
  - inverse(): Remove a row from the current window.
  - finalize(): Return the final result of the aggregate as a type natively supported by SQLite.

The number of arguments that the step() and value() methods must accept is controlled by num_params.

Set to None to remove an existing SQL aggregate window function.    Raises:

NotSupportedError – If used with a version of SQLite older than 3.25.0, which does not support aggregate window functions.

Added in version 3.11.

Example:

## Connection objects   class sqlite3.Connection (cont. 4)

```
# Example taken from https://www.sqlite.org/windowfunctions.html#udfwinfunc
class WindowSumInt:
    def __init__(self):
        self.count = 0

    def step(self, value):
        """Add a row to the current window."""
        self.count += value

    def value(self):
        """Return the current value of the aggregate."""
        return self.count

    def inverse(self, value):
        """Remove a row from the current window."""
        self.count -= value

    def finalize(self):
        """Return the final value of the aggregate.

        Any clean-up actions should be placed here.
        """
        return self.count

con = sqlite3.connect(":memory:")
cur = con.execute("CREATE TABLE test(x, y)")
values = [
    ("a", 4),
    ("b", 5),
    ("c", 3),
    ("d", 8),
    ("e", 1),
]
cur.executemany("INSERT INTO test VALUES(?, ?)", values)
con.create_window_function("sumint", 1, WindowSumInt)
cur.execute("""
    SELECT x, sumint(y) OVER (
        ORDER BY x ROWS BETWEEN 1 PRECEDING AND 1 FOLLOWING
    ) AS sum_y
    FROM test ORDER BY x
""")
print(cur.fetchall())
con.close()

```

     create_collation(name, callable, /)

Create a collation named name using the collating function callable. callable is passed two [string](https://docs.python.org/3/builtins/stdtypes.html#str) arguments, and it should return an [integer](https://docs.python.org/3/builtins/functions.html#int):
- 1 if the first is ordered higher than the second
- -1 if the first is ordered lower than the second
- 0 if they are ordered equal

The following example shows a reverse sorting collation:
