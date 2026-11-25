---
title: "os — Miscellaneous operating system interfaces: File Descriptor Operations (cont. 6)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: File Descriptor Operations (cont. 6)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-12.md
  - by-subject/python/3/python-3-library-os-14.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: File Descriptor Operations (cont. 6).

## File Descriptor Operations (cont. 6)

Adjust the file offset to the next location containing a hole, relative to the seek position. A hole is defined as a sequence of zeros.

Note

These operations only make sense for filesystems that support them.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 3.1, macOS, Unix

Added in version 3.3.     os.open(path, flags, mode=0o777, *, dir_fd=None)

Open the file path and set various flags according to flags and possibly its mode according to mode. When computing mode, the current umask value is first masked out. Return the file descriptor for the newly opened file. The new file descriptor is non-inheritable.

For a description of the flag and mode values, see the C run-time documentation; flag constants (like O_RDONLY and O_WRONLY) are defined in the os module. In particular, on Windows adding O_BINARY is needed to open files in binary mode.

This function can support paths relative to directory descriptors with the dir_fd parameter.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) open with arguments path, mode, flags.

Changed in version 3.4: The new file descriptor is now non-inheritable.

Note

This function is intended for low-level I/O. For normal usage, use the built-in function open(), which returns a [file object](https://docs.python.org/3/glossary.html#term-file-object) with [read()](by-subject/python/3/python-3-library-io.md) and [write()](by-subject/python/3/python-3-library-io.md) methods. To wrap a file descriptor in a file object, use fdopen().

Changed in version 3.3: Added the dir_fd parameter.

Changed in version 3.5: If the system call is interrupted and the signal handler does not raise an exception, the function now retries the system call instead of raising an [InterruptedError](https://docs.python.org/3/builtins/exceptions.html#InterruptedError) exception (see [PEP 475](https://peps.python.org/pep-0475/) for the rationale).

Changed in version 3.6: Accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object).

## File Descriptor Operations (cont. 7)

The following constants are options for the flags parameter to the open() function. They can be combined using the bitwise OR operator |. Some of them are not available on all platforms. For descriptions of their availability and use, consult the [open(2)](https://manpages.debian.org/open(2)) manual page on Unix or [the MSDN](https://msdn.microsoft.com/en-us/library/z0kc8e3z.aspx) on Windows.   os.O_RDONLY  os.O_WRONLY  os.O_RDWR  os.O_APPEND  os.O_CREAT  os.O_EXCL  os.O_TRUNC

The above constants are available on Unix and Windows.    os.O_DSYNC  os.O_RSYNC  os.O_SYNC  os.O_NDELAY  os.O_NONBLOCK  os.O_NOCTTY  os.O_CLOEXEC

The above constants are only available on Unix.

Changed in version 3.3: Add O_CLOEXEC constant.     os.O_BINARY  os.O_NOINHERIT  os.O_SHORT_LIVED  os.O_TEMPORARY  os.O_RANDOM  os.O_SEQUENTIAL  os.O_TEXT

The above constants are only available on Windows.    os.O_EVTONLY  os.O_FSYNC  os.O_SYMLINK  os.O_NOFOLLOW_ANY

The above constants are only available on macOS.

Changed in version 3.10: Add O_EVTONLY, O_FSYNC, O_SYMLINK and O_NOFOLLOW_ANY constants.     os.O_ASYNC  os.O_DIRECT  os.O_DIRECTORY  os.O_NOFOLLOW  os.O_NOATIME  os.O_PATH  os.O_TMPFILE  os.O_SHLOCK  os.O_EXLOCK

The above constants are extensions and not present if they are not defined by the C library.

Changed in version 3.4: Add O_PATH on systems that support it. Add O_TMPFILE, only available on Linux Kernel 3.11 or newer.     os.openpty()

Open a new pseudo-terminal pair. Return a pair of file descriptors (master, slave) for the pty and the tty, respectively. The new file descriptors are non-inheritable. For a (slightly) more portable approach, use the [pty](https://docs.python.org/3/library/pty.html#module-pty) module.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.

Changed in version 3.4: The new file descriptors are now non-inheritable.     os.pipe()
