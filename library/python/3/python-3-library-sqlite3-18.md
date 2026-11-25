---
title: "sqlite3 — DB-API 2.0 interface for SQLite databases: Exceptions"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sqlite3.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sqlite3 — DB-API 2.0 interface for SQLite databases: Exceptions."
relates_to:
  - by-subject/python/3/python-3-library-sqlite3.md
  - by-subject/python/3/python-3-library-sqlite3-17.md
  - by-subject/python/3/python-3-library-sqlite3-19.md
---

# sqlite3 — DB-API 2.0 interface for SQLite databases

> Source: https://docs.python.org/3/library/sqlite3.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sqlite3 — DB-API 2.0 interface for SQLite databases: Exceptions.

## Exceptions

The exception hierarchy is defined by the DB-API 2.0 ([PEP 249](https://peps.python.org/pep-0249/)).   exception sqlite3.Warning

This exception is not currently raised by the sqlite3 module, but may be raised by applications using sqlite3, for example if a user-defined function truncates data while inserting. Warning is a subclass of [Exception](https://docs.python.org/3/builtins/exceptions.html#Exception).    exception sqlite3.Error

The base class of the other exceptions in this module. Use this to catch all errors with one single [except](https://docs.python.org/3/reference/compound_stmts.html#except) statement. Error is a subclass of [Exception](https://docs.python.org/3/builtins/exceptions.html#Exception).

If the exception originated from within the SQLite library, the following two attributes are added to the exception:   sqlite_errorcode

The numeric error code from the [SQLite API](https://sqlite.org/rescode.html)

Added in version 3.11.     sqlite_errorname

The symbolic name of the numeric error code from the [SQLite API](https://sqlite.org/rescode.html)

Added in version 3.11.      exception sqlite3.InterfaceError

Exception raised for misuse of the low-level SQLite C API. In other words, if this exception is raised, it probably indicates a bug in the sqlite3 module. InterfaceError is a subclass of Error.    exception sqlite3.DatabaseError

Exception raised for errors that are related to the database. This serves as the base exception for several types of database errors. It is only raised implicitly through the specialised subclasses. DatabaseError is a subclass of Error.    exception sqlite3.DataError

Exception raised for errors caused by problems with the processed data, like numeric values out of range, and strings which are too long. DataError is a subclass of DatabaseError.    exception sqlite3.OperationalError

## Exceptions (cont. 1)

Exception raised for errors that are related to the database’s operation, and not necessarily under the control of the programmer. For example, the database path is not found, or a transaction could not be processed. OperationalError is a subclass of DatabaseError.    exception sqlite3.IntegrityError

Exception raised when the relational integrity of the database is affected, e.g. a foreign key check fails. It is a subclass of DatabaseError.    exception sqlite3.InternalError

Exception raised when SQLite encounters an internal error. If this is raised, it may indicate that there is a problem with the runtime SQLite library. InternalError is a subclass of DatabaseError.    exception sqlite3.ProgrammingError

Exception raised for sqlite3 API programming errors, for example supplying the wrong number of bindings to a query, or trying to operate on a closed Connection. ProgrammingError is a subclass of DatabaseError.    exception sqlite3.NotSupportedError

Exception raised in case a method or database API is not supported by the underlying SQLite library. For example, setting deterministic to True in create_function(), if the underlying SQLite library does not support deterministic functions. NotSupportedError is a subclass of DatabaseError.
