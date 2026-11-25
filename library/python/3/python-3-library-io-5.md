---
title: "io — Core tools for working with streams: I/O base classes   class io.IOBase (cont. 2)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/io.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use io — Core tools for working with streams: I/O base classes   class io.IOBase (cont. 2)."
relates_to:
  - by-subject/python/3/python-3-library-io.md
  - by-subject/python/3/python-3-library-io-4.md
  - by-subject/python/3/python-3-library-io-6.md
---

# io — Core tools for working with streams

> Source: https://docs.python.org/3/library/io.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use io — Core tools for working with streams: I/O base classes   class io.IOBase (cont. 2).

## I/O base classes   class io.IOBase (cont. 2)

Change the stream position to the given byte offset, interpreted relative to the position indicated by whence, and return the new absolute position. Values for whence are:
- [os.SEEK_SET](by-subject/python/3/python-3-library-os.md) or 0 – start of the stream (the default); offset should be zero or positive
- [os.SEEK_CUR](by-subject/python/3/python-3-library-os.md) or 1 – current stream position; offset may be negative
- [os.SEEK_END](by-subject/python/3/python-3-library-os.md) or 2 – end of the stream; offset is usually negative

Added in version 3.1: The SEEK_* constants.

Added in version 3.3: Some operating systems could support additional values, like [os.SEEK_HOLE](by-subject/python/3/python-3-library-os.md) or [os.SEEK_DATA](by-subject/python/3/python-3-library-os.md). The valid values for a file could depend on it being open in text or binary mode.     seekable()

Return True if the stream supports random access. If False, seek(), tell() and truncate() will raise [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError).    tell()

Return the current stream position.    truncate(size=None, /)

Resize the stream to the given size in bytes (or the current position if size is not specified). The current stream position isn’t changed. This resizing can extend or reduce the current file size. In case of extension, the contents of the new file area depend on the platform (on most systems, additional bytes are zero-filled). The new file size is returned.

Changed in version 3.5: Windows will now zero-fill files when extending.     writable()

Return True if the stream supports writing. If False, write() and truncate() will raise [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError).    writelines(lines, /)

Write a list of lines to the stream. Line separators are not added, so it is usual for each of the lines provided to have a line separator at the end.    __del__()

## I/O base classes   class io.IOBase (cont. 3)

Prepare for object destruction. IOBase provides a default implementation of this method that calls the instance’s close() method.     class io.RawIOBase

Base class for raw binary streams. It inherits from IOBase.

Raw binary streams typically provide low-level access to an underlying OS device or API, and do not try to encapsulate it in high-level primitives (this functionality is done at a higher-level in buffered binary streams and text streams, described later in this page).

RawIOBase provides these methods in addition to those from IOBase:   read(size=-1, /)

Read up to size bytes from the object and return them. As a convenience, if size is unspecified or -1, all bytes until EOF are returned.

Attempts to make only one system call but will retry if interrupted and the signal handler does not raise an exception (see [PEP 475](https://peps.python.org/pep-0475/) for the rationale). This means fewer than size bytes may be returned if the operating system call returns fewer than size bytes.

If 0 bytes are returned, and size was not 0, this indicates end of file. If the object is in non-blocking mode and no bytes are available, None is returned.

The default implementation defers to readall() and readinto().    readall()

Read and return all the bytes from the stream until EOF, using multiple calls to the stream if necessary.

If 0 bytes are returned this indicates end of file. If the object is in non-blocking mode and the underlying read() returns None indicating no bytes are available, None is returned.    readinto(b, /)

Read bytes into a pre-allocated, writable [bytes-like object](https://docs.python.org/3/glossary.html#term-bytes-like-object) b, and return the number of bytes read. For example, b might be a [bytearray](https://docs.python.org/3/builtins/stdtypes.html#bytearray).
