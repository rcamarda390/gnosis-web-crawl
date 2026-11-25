---
title: "io — Core tools for working with streams: Buffered streams (cont. 4)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/io.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use io — Core tools for working with streams: Buffered streams (cont. 4)."
relates_to:
  - by-subject/python/3/python-3-library-io.md
  - by-subject/python/3/python-3-library-io-8.md
  - by-subject/python/3/python-3-library-io-10.md
---

# io — Core tools for working with streams

> Source: https://docs.python.org/3/library/io.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use io — Core tools for working with streams: Buffered streams (cont. 4).

## Buffered streams (cont. 4)

Return bytes from the stream without advancing the position. The number of bytes returned may be less or more than requested. If the underlying raw stream is non-blocking and the operation would block, returns empty bytes.    read(size=-1, /)

In BufferedReader this is the same as io.BufferedIOBase.read()    read1(size=-1, /)

In BufferedReader this is the same as io.BufferedIOBase.read1()

Changed in version 3.7: The size argument is now optional.      class io.BufferedWriter(raw, buffer_size=DEFAULT_BUFFER_SIZE)

A buffered binary stream providing higher-level access to a writeable, non seekable RawIOBase raw binary stream. It inherits from BufferedIOBase.

When writing to this object, data is normally placed into an internal buffer. The buffer will be written out to the underlying RawIOBase object under various conditions, including:
- when the buffer gets too small for all pending data;
- when flush() is called;
- when a seek() is requested (for BufferedRandom objects);
- when the BufferedWriter object is closed or destroyed.

The constructor creates a BufferedWriter for the given writeable raw stream. If the buffer_size is not given, it defaults to DEFAULT_BUFFER_SIZE.

BufferedWriter provides or overrides these methods in addition to those from BufferedIOBase and IOBase:   flush()

Force bytes held in the buffer into the raw stream. A [BlockingIOError](https://docs.python.org/3/builtins/exceptions.html#BlockingIOError) should be raised if the raw stream blocks.    write(b, /)

## Buffered streams (cont. 5)

Write the [bytes-like object](https://docs.python.org/3/glossary.html#term-bytes-like-object), b, and return the number of bytes written. When in non-blocking mode, a [BlockingIOError](https://docs.python.org/3/builtins/exceptions.html#BlockingIOError) with [BlockingIOError.characters_written](https://docs.python.org/3/builtins/exceptions.html#BlockingIOError.characters_written) set is raised if the buffer needs to be written out but the raw stream blocks.     class io.BufferedRandom(raw, buffer_size=DEFAULT_BUFFER_SIZE)

A buffered binary stream implementing BufferedIOBase interfaces providing higher-level access to a seekable RawIOBase raw binary stream.

The constructor creates a reader and writer for a seekable raw stream, given in the first argument. If the buffer_size is omitted it defaults to DEFAULT_BUFFER_SIZE.

BufferedRandom is capable of anything BufferedReader or BufferedWriter can do. In addition, seek() and tell() are guaranteed to be implemented.    class io.BufferedRWPair(reader, writer, buffer_size=DEFAULT_BUFFER_SIZE, /)

A buffered binary stream providing higher-level access to two non seekable RawIOBase raw binary streams—one readable, the other writeable. It inherits from BufferedIOBase.

reader and writer are RawIOBase objects that are readable and writeable respectively. If the buffer_size is omitted it defaults to DEFAULT_BUFFER_SIZE.

BufferedRWPair implements all of BufferedIOBase's methods except for detach(), which raises UnsupportedOperation.

Warning

BufferedRWPair does not attempt to synchronize accesses to its underlying raw streams. You should not pass it the same object as reader and writer; use BufferedRandom instead.
