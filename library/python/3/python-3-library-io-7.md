---
title: "io — Core tools for working with streams: Buffered streams"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/io.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use io — Core tools for working with streams: Buffered streams."
relates_to:
  - by-subject/python/3/python-3-library-io.md
  - by-subject/python/3/python-3-library-io-6.md
  - by-subject/python/3/python-3-library-io-8.md
---

# io — Core tools for working with streams

> Source: https://docs.python.org/3/library/io.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use io — Core tools for working with streams: Buffered streams.

## Buffered streams

Buffered I/O streams provide a higher-level interface to an I/O device than raw I/O does.   class io.BufferedIOBase

Base class for binary streams that support some kind of buffering. It inherits from IOBase.

The main difference with RawIOBase is that methods read(), readinto() and write() will try (respectively) to read as much input as requested or to emit all provided data.

In addition, if the underlying raw stream is in non-blocking mode, when the system returns would block write() will raise [BlockingIOError](https://docs.python.org/3/builtins/exceptions.html#BlockingIOError) with [BlockingIOError.characters_written](https://docs.python.org/3/builtins/exceptions.html#BlockingIOError.characters_written) and read() will return data read so far or None if no data is available.

Besides, the read() method does not have a default implementation that defers to readinto().

A typical BufferedIOBase implementation should not inherit from a RawIOBase implementation, but wrap one, like BufferedWriter and BufferedReader do.

BufferedIOBase provides or overrides these data attributes and methods in addition to those from IOBase:   raw

The underlying raw stream (a RawIOBase instance) that BufferedIOBase deals with. This is not part of the BufferedIOBase API and may not exist on some implementations.    detach()

Separate the underlying raw stream from the buffer and return it.

After the raw stream has been detached, the buffer is in an unusable state.

Some buffers, like BytesIO, do not have the concept of a single raw stream to return from this method. They raise UnsupportedOperation.

Added in version 3.1.     read(size=-1, /)

## Buffered streams (cont. 1)

Read and return up to size bytes. If the argument is omitted, None, or negative read as much as possible.

Fewer bytes may be returned than requested. An empty [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes) object is returned if the stream is already at EOF. More than one read may be made and calls may be retried if specific errors are encountered, see [os.read()](by-subject/python/3/python-3-library-os.md) and [PEP 475](https://peps.python.org/pep-0475/) for more details. Less than size bytes being returned does not imply that EOF is imminent.

When reading as much as possible the default implementation will use raw.readall if available (which should implement RawIOBase.readall()), otherwise will read in a loop until read returns None, an empty [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes), or a non-retryable error. For most streams this is to EOF, but for non-blocking streams more data may become available.

Note

When the underlying raw stream is non-blocking, implementations may either raise [BlockingIOError](https://docs.python.org/3/builtins/exceptions.html#BlockingIOError) or return None if no data is available. io implementations return None.     read1(size=-1, /)

Read and return up to size bytes, calling readinto() which may retry if [EINTR](https://docs.python.org/3/library/errno.html#errno.EINTR) is encountered per [PEP 475](https://peps.python.org/pep-0475/). If size is -1 or not provided, the implementation will choose an arbitrary value for size.

Note

When the underlying raw stream is non-blocking, implementations may either raise [BlockingIOError](https://docs.python.org/3/builtins/exceptions.html#BlockingIOError) or return None if no data is available. io implementations return None.     readinto(b, /)

Read bytes into a pre-allocated, writable [bytes-like object](https://docs.python.org/3/glossary.html#term-bytes-like-object) b and return the number of bytes read. For example, b might be a [bytearray](https://docs.python.org/3/builtins/stdtypes.html#bytearray).
