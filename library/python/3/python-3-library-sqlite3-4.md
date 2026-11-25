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
  - by-subject/python/3/python-3-library-sqlite3-3.md
  - by-subject/python/3/python-3-library-sqlite3-5.md
---

# sqlite3 — DB-API 2.0 interface for SQLite databases

> Source: https://docs.python.org/3/library/sqlite3.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sqlite3 — DB-API 2.0 interface for SQLite databases: Module functions   sqlite3.connect(database, *, timeout=5.0, detect.

## Module functions   sqlite3.connect(database, *, timeout=5.0, detect_types=0, isolation_level='DEFERRED', check_same_thread=True, factory=sqlite3.Connection, cached_statements=128, uri=False, autocommit=sqlite3.LEGACY_TRANSACTION_CONTROL) (cont. 1)

- check_same_thread ([bool](https://docs.python.org/3/builtins/functions.html#bool)) – If True (default), ProgrammingError will be raised if the database connection is used by a thread other than the one that created it. If False, the connection may be accessed in multiple threads; write operations may need to be serialized by the user to avoid data corruption. See threadsafety for more information.
- factory (Connection) – A custom subclass of Connection to create the connection with, if not the default Connection class.
- cached_statements ([int](https://docs.python.org/3/builtins/functions.html#int)) – The number of statements that sqlite3 should internally cache for this connection, to avoid parsing overhead. By default, 128 statements.
- uri ([bool](https://docs.python.org/3/builtins/functions.html#bool)) – If set to True, database is interpreted as a URI with a file path and an optional query string. The scheme part must be "file:", and the path can be relative or absolute. The query string allows passing parameters to SQLite, enabling various How to work with SQLite URIs.
- autocommit ([bool](https://docs.python.org/3/builtins/functions.html#bool)) – Control [PEP 249](https://peps.python.org/pep-0249/) transaction handling behaviour. See Connection.autocommit and Transaction control via the autocommit attribute for more information. autocommit currently defaults to LEGACY_TRANSACTION_CONTROL. The default will change to False in a future Python release.   Return type:

Connection

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) sqlite3.connect with argument database.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) sqlite3.connect/handle with argument connection_handle.

Changed in version 3.4: Added the uri parameter.
