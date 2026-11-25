---
title: "io — Core tools for working with streams: Buffered streams (cont. 2)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/io.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use io — Core tools for working with streams: Buffered streams (cont. 2)."
relates_to:
  - by-subject/python/3/python-3-library-io.md
  - by-subject/python/3/python-3-library-io-7.md
  - by-subject/python/3/python-3-library-io-9.md
---

# io — Core tools for working with streams

> Source: https://docs.python.org/3/library/io.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use io — Core tools for working with streams: Buffered streams (cont. 2).

## Buffered streams (cont. 2)

Like read(), multiple reads may be issued to the underlying raw stream, unless the latter is interactive.

A [BlockingIOError](https://docs.python.org/3/builtins/exceptions.html#BlockingIOError) is raised if the underlying raw stream is in non blocking-mode, and has no data available at the moment.    readinto1(b, /)

Read bytes into a pre-allocated, writable [bytes-like object](https://docs.python.org/3/glossary.html#term-bytes-like-object) b, using at most one call to the underlying raw stream’s read() (or readinto()) method. Return the number of bytes read.

A [BlockingIOError](https://docs.python.org/3/builtins/exceptions.html#BlockingIOError) is raised if the underlying raw stream is in non blocking-mode, and has no data available at the moment.

Added in version 3.5.     write(b, /)

Write the given [bytes-like object](https://docs.python.org/3/glossary.html#term-bytes-like-object), b, and return the number of bytes written (always equal to the length of b in bytes, since if the write fails an [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) will be raised). Depending on the actual implementation, these bytes may be readily written to the underlying stream, or held in a buffer for performance and latency reasons.

When in non-blocking mode, a [BlockingIOError](https://docs.python.org/3/builtins/exceptions.html#BlockingIOError) is raised if the data needed to be written to the raw stream but it couldn’t accept all the data without blocking.

The caller may release or mutate b after this method returns, so the implementation should only access b during the method call.     class io.BytesIO(initial_bytes=b'')

A binary stream using an in-memory bytes buffer. It inherits from BufferedIOBase. The buffer is discarded when the close() method is called.

The optional argument initial_bytes is a [bytes-like object](https://docs.python.org/3/glossary.html#term-bytes-like-object) that contains initial data.

## Buffered streams (cont. 3)

Methods may be used from multiple threads without external locking in [free-threaded builds](https://docs.python.org/3/glossary.html#term-free-threaded-build).

BytesIO provides or overrides these methods in addition to those from BufferedIOBase and IOBase:   getbuffer()

Return a readable and writable view over the contents of the buffer without copying them. Also, mutating the view will transparently update the contents of the buffer:

```
>>> b = io.BytesIO(b"abcdef")
>>> view = b.getbuffer()
>>> view[2:4] = b"56"
>>> b.getvalue()
b'ab56ef'

```

Note

As long as the view exists, the BytesIO object cannot be resized or closed.

Added in version 3.2.     getvalue()

Return [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes) containing the entire contents of the buffer.    read1(size=-1, /)

In BytesIO, this is the same as read().

Changed in version 3.7: The size argument is now optional.     readinto1(b, /)

In BytesIO, this is the same as readinto().

Added in version 3.5.      class io.BufferedReader(raw, buffer_size=DEFAULT_BUFFER_SIZE)

A buffered binary stream providing higher-level access to a readable, non seekable RawIOBase raw binary stream. It inherits from BufferedIOBase.

When reading data from this object, a larger amount of data may be requested from the underlying raw stream, and kept in an internal buffer. The buffered data can then be returned directly on subsequent reads.

The constructor creates a BufferedReader for the given readable raw stream and buffer_size. If buffer_size is omitted, DEFAULT_BUFFER_SIZE is used.

BufferedReader provides or overrides these methods in addition to those from BufferedIOBase and IOBase:   peek(size=0, /)
