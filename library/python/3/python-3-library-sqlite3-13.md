---
title: "sqlite3 — DB-API 2.0 interface for SQLite databases: Connection objects   class sqlite3.Connection (cont. 11)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sqlite3.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sqlite3 — DB-API 2.0 interface for SQLite databases: Connection objects   class sqlite3.Connection (cont. 11)."
relates_to:
  - by-subject/python/3/python-3-library-sqlite3.md
  - by-subject/python/3/python-3-library-sqlite3-12.md
  - by-subject/python/3/python-3-library-sqlite3-14.md
---

# sqlite3 — DB-API 2.0 interface for SQLite databases

> Source: https://docs.python.org/3/library/sqlite3.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sqlite3 — DB-API 2.0 interface for SQLite databases: Connection objects   class sqlite3.Connection (cont. 11).

## Connection objects   class sqlite3.Connection (cont. 11)

Serialize a database into a [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes) object. For an ordinary on-disk database file, the serialization is just a copy of the disk file. For an in-memory database or a “temp” database, the serialization is the same sequence of bytes which would be written to disk if that database were backed up to disk.  Parameters:

name ([str](https://docs.python.org/3/builtins/stdtypes.html#str)) – The database name to be serialized. Defaults to "main".  Return type:

[bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes)

Note

This method is only available if the underlying SQLite library has the serialize API.

Added in version 3.11.     deserialize(data, /, *, name='main')

Deserialize a serialized database into a Connection. This method causes the database connection to disconnect from database name, and reopen name as an in-memory database based on the serialization contained in data.  Parameters:
- data ([bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes)) – A serialized database.
- name ([str](https://docs.python.org/3/builtins/stdtypes.html#str)) – The database name to deserialize into. Defaults to "main".   Raises:
- OperationalError – If the database connection is currently involved in a read transaction or a backup operation.
- DatabaseError – If data does not contain a valid SQLite database.
- [OverflowError](https://docs.python.org/3/builtins/exceptions.html#OverflowError) – If [len(data)](https://docs.python.org/3/builtins/functions.html#len) is larger than 2**63 - 1.

Note

This method is only available if the underlying SQLite library has the deserialize API.

Added in version 3.11.     autocommit

## Connection objects   class sqlite3.Connection (cont. 12)

This attribute controls [PEP 249](https://peps.python.org/pep-0249/)-compliant transaction behaviour. autocommit has three allowed values:
- False: Select [PEP 249](https://peps.python.org/pep-0249/)-compliant transaction behaviour, implying that sqlite3 ensures a transaction is always open. Use commit() and rollback() to close transactions.

This is the recommended value of autocommit.
- True: Use SQLite’s [autocommit mode](https://www.sqlite.org/lang_transaction.html#implicit_versus_explicit_transactions). commit() and rollback() have no effect in this mode.
- LEGACY_TRANSACTION_CONTROL: Pre-Python 3.12 (non-[PEP 249](https://peps.python.org/pep-0249/)-compliant) transaction control. See isolation_level for more details.

This is currently the default value of autocommit.

Changing autocommit to False will open a new transaction, and changing it to True will commit any pending transaction.

See Transaction control via the autocommit attribute for more details.

Note

The isolation_level attribute has no effect unless autocommit is LEGACY_TRANSACTION_CONTROL.

Added in version 3.12.     in_transaction

This read-only attribute corresponds to the low-level SQLite [autocommit mode](https://www.sqlite.org/lang_transaction.html#implicit_versus_explicit_transactions).

True if a transaction is active (there are uncommitted changes), False otherwise.

Added in version 3.2.     isolation_level
