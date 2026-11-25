---
title: "sqlite3 — DB-API 2.0 interface for SQLite databases: Row objects   class sqlite3.Row"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sqlite3.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sqlite3 — DB-API 2.0 interface for SQLite databases: Row objects   class sqlite3.Row."
relates_to:
  - by-subject/python/3/python-3-library-sqlite3.md
  - by-subject/python/3/python-3-library-sqlite3-16.md
  - by-subject/python/3/python-3-library-sqlite3-18.md
---

# sqlite3 — DB-API 2.0 interface for SQLite databases

> Source: https://docs.python.org/3/library/sqlite3.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sqlite3 — DB-API 2.0 interface for SQLite databases: Row objects   class sqlite3.Row.

## Row objects   class sqlite3.Row

A Row instance serves as a highly optimized row_factory for Connection objects. It supports iteration, equality testing, [len()](https://docs.python.org/3/builtins/functions.html#len), and [mapping](https://docs.python.org/3/glossary.html#term-mapping) access by column name and index.

Two Row objects compare equal if they have identical column names and values.

See How to create and use row factories for more details.   keys()

Return a [list](https://docs.python.org/3/builtins/stdtypes.html#list) of column names as [strings](https://docs.python.org/3/builtins/stdtypes.html#str). Immediately after a query, it is the first member of each tuple in Cursor.description.

Changed in version 3.5: Added support of slicing.

## Blob objects   class sqlite3.Blob

Added in version 3.11.

A Blob instance is a [file-like object](https://docs.python.org/3/glossary.html#term-file-like-object) that can read and write data in an SQLite BLOB. Call [len(blob)](https://docs.python.org/3/builtins/functions.html#len) to get the size (number of bytes) of the blob. Use indices and [slices](https://docs.python.org/3/glossary.html#term-slice) for direct access to the blob data.

Use the Blob as a [context manager](https://docs.python.org/3/glossary.html#term-context-manager) to ensure that the blob handle is closed after use.

```
con = sqlite3.connect(":memory:")
con.execute("CREATE TABLE test(blob_col blob)")
con.execute("INSERT INTO test(blob_col) VALUES(zeroblob(13))")

# Write to our blob, using two write operations:
with con.blobopen("test", "blob_col", 1) as blob:
    blob.write(b"hello, ")
    blob.write(b"world.")
    # Modify the first and last bytes of our blob
    blob[0] = ord("H")
    blob[-1] = ord("!")

# Read the contents of our blob
with con.blobopen("test", "blob_col", 1) as blob:
    greeting = blob.read()

print(greeting)  # outputs "b'Hello, world!'"
con.close()

```

    close()

Close the blob.

The blob will be unusable from this point onward. An Error (or subclass) exception will be raised if any further operation is attempted with the blob.    read(length=-1, /)

Read length bytes of data from the blob at the current offset position. If the end of the blob is reached, the data up to EOF will be returned. When length is not specified, or is negative, read() will read until the end of the blob.    write(data, /)

Write data to the blob at the current offset. This function cannot change the blob length. Writing beyond the end of the blob will raise [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError).    tell()

Return the current access position of the blob.    seek(offset, origin=os.SEEK_SET, /)

## Blob objects   class sqlite3.Blob (cont. 1)

Set the current access position of the blob to offset. The origin argument defaults to [os.SEEK_SET](by-subject/python/3/python-3-library-os.md) (absolute blob positioning). Other values for origin are [os.SEEK_CUR](by-subject/python/3/python-3-library-os.md) (seek relative to the current position) and [os.SEEK_END](by-subject/python/3/python-3-library-os.md) (seek relative to the blob’s end).

## PrepareProtocol objects   class sqlite3.PrepareProtocol

The PrepareProtocol type’s single purpose is to act as a [PEP 246](https://peps.python.org/pep-0246/) style adaption protocol for objects that can adapt themselves to native SQLite types.
