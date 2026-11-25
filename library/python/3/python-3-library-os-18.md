---
title: "os — Miscellaneous operating system interfaces: File Descriptor Operations (cont. 16)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: File Descriptor Operations (cont. 16)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-17.md
  - by-subject/python/3/python-3-library-os-19.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: File Descriptor Operations (cont. 16).

## File Descriptor Operations (cont. 16)

Return the process group associated with the terminal given by fd (an open file descriptor as returned by os.open()).

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.     os.tcsetpgrp(fd, pg, /)

Set the process group associated with the terminal given by fd (an open file descriptor as returned by os.open()) to pg.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.     os.ttyname(fd, /)

Return a string which specifies the terminal device associated with file descriptor fd. If fd is not associated with a terminal device, an exception is raised.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix.     os.unlockpt(fd, /)

Unlock the slave pseudo-terminal device associated with the master pseudo-terminal device to which the file descriptor fd refers. The file descriptor fd is not closed upon failure.

Calls the C standard library function unlockpt().

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.

Added in version 3.13.     os.write(fd, str, /)

Write the bytestring in str to file descriptor fd.

Return the number of bytes actually written.

Note

This function is intended for low-level I/O and must be applied to a file descriptor as returned by os.open() or pipe(). To write a “file object” returned by the built-in function [open()](https://docs.python.org/3/builtins/functions.html#open) or by popen() or fdopen(), or [sys.stdout](by-subject/python/3/python-3-library-sys.md) or [sys.stderr](by-subject/python/3/python-3-library-sys.md), use its [write()](by-subject/python/3/python-3-library-io.md) method.

Changed in version 3.5: If the system call is interrupted and the signal handler does not raise an exception, the function now retries the system call instead of raising an [InterruptedError](https://docs.python.org/3/builtins/exceptions.html#InterruptedError) exception (see [PEP 475](https://peps.python.org/pep-0475/) for the rationale).     os.writev(fd, buffers, /)

## File Descriptor Operations (cont. 17)

Write the contents of buffers to file descriptor fd. buffers must be a sequence of [bytes-like objects](https://docs.python.org/3/glossary.html#term-bytes-like-object). Buffers are processed in array order. Entire contents of the first buffer is written before proceeding to the second, and so on.

Returns the total number of bytes actually written.

The operating system may set a limit (sysconf() value 'SC_IOV_MAX') on the number of buffers that can be used.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix.

Added in version 3.3.

## Querying the size of a terminal

Added in version 3.3.    os.get_terminal_size(fd=STDOUT_FILENO, /)

Return the size of the terminal window as (columns, lines), tuple of type terminal_size.

The optional argument fd (default STDOUT_FILENO, or standard output) specifies which file descriptor should be queried.

If the file descriptor is not connected to a terminal, an [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) is raised.

[shutil.get_terminal_size()](by-subject/python/3/python-3-library-shutil.md) is the high-level function which should normally be used, os.get_terminal_size is the low-level implementation.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, Windows.     class os.terminal_size

A subclass of tuple, holding (columns, lines) of the terminal window size.   columns

Width of the terminal window in characters.    lines

Height of the terminal window in characters.
