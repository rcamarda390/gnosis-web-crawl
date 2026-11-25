---
title: "os — Miscellaneous operating system interfaces: File Descriptor Operations (cont. 12)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: File Descriptor Operations (cont. 12)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-15.md
  - by-subject/python/3/python-3-library-os-17.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: File Descriptor Operations (cont. 12).

## File Descriptor Operations (cont. 12)

Read at most n bytes from file descriptor fd.

Return a bytestring containing the bytes read. If the end of the file referred to by fd has been reached, an empty bytes object is returned.

Note

This function is intended for low-level I/O and must be applied to a file descriptor as returned by os.open() or pipe(). To read a “file object” returned by the built-in function [open()](https://docs.python.org/3/builtins/functions.html#open) or by popen() or fdopen(), or [sys.stdin](by-subject/python/3/python-3-library-sys.md), use its [read()](by-subject/python/3/python-3-library-io.md) or [readline()](by-subject/python/3/python-3-library-io.md) methods.

Changed in version 3.5: If the system call is interrupted and the signal handler does not raise an exception, the function now retries the system call instead of raising an [InterruptedError](https://docs.python.org/3/builtins/exceptions.html#InterruptedError) exception (see [PEP 475](https://peps.python.org/pep-0475/) for the rationale).     os.readinto(fd, buffer, /)

Read from a file descriptor fd into a mutable [buffer object](https://docs.python.org/3/c-api/buffer.html#bufferobjects) buffer.

The buffer should be mutable and [bytes-like](https://docs.python.org/3/glossary.html#term-bytes-like-object). On success, returns the number of bytes read. Less bytes may be read than the size of the buffer. The underlying system call will be retried when interrupted by a signal, unless the signal handler raises an exception. Other errors will not be retried and an error will be raised.

Returns 0 if fd is at end of file or if the provided buffer has length 0 (which can be used to check for errors without reading data). Never returns negative.

Note

## File Descriptor Operations (cont. 13)

This function is intended for low-level I/O and must be applied to a file descriptor as returned by os.open() or os.pipe(). To read a “file object” returned by the built-in function [open()](https://docs.python.org/3/builtins/functions.html#open), or [sys.stdin](by-subject/python/3/python-3-library-sys.md), use its member functions, for example [io.BufferedIOBase.readinto()](by-subject/python/3/python-3-library-io.md), [io.BufferedIOBase.read()](by-subject/python/3/python-3-library-io.md), or [io.TextIOBase.read()](by-subject/python/3/python-3-library-io.md)

Added in version 3.14.     os.sendfile(out_fd, in_fd, offset, count)  os.sendfile(out_fd, in_fd, offset, count, headers=(), trailers=(), flags=0)

Copy count bytes from file descriptor in_fd to file descriptor out_fd starting at offset. Return the number of bytes sent. When EOF is reached return 0.

The first function notation is supported by all platforms that define sendfile().

On Linux, if offset is given as None, the bytes are read from the current position of in_fd and the position of in_fd is updated.

The second case may be used on macOS and FreeBSD where headers and trailers are arbitrary sequences of buffers that are written before and after the data from in_fd is written. It returns the same as the first case.

On macOS and FreeBSD, a value of 0 for count specifies to send until the end of in_fd is reached.

All platforms support sockets as out_fd file descriptor, and some platforms allow other types (e.g. regular file, pipe) as well.

Cross-platform applications should not use headers, trailers and flags arguments.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.

Note

For a higher-level wrapper of sendfile(), see [socket.socket.sendfile()](https://docs.python.org/3/library/socket.html#socket.socket.sendfile).

Added in version 3.3.

Changed in version 3.9: Parameters out and in was renamed to out_fd and in_fd.     os.SF_NODISKIO  os.SF_MNOWAIT  os.SF_SYNC

Parameters to the sendfile() function, if the implementation supports them.
