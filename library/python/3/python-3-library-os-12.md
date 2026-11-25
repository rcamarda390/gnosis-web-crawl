---
title: "os — Miscellaneous operating system interfaces: File Descriptor Operations (cont. 4)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: File Descriptor Operations (cont. 4)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-11.md
  - by-subject/python/3/python-3-library-os-13.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: File Descriptor Operations (cont. 4).

## File Descriptor Operations (cont. 4)

Truncate the file corresponding to file descriptor fd, so that it is at most length bytes in size. As of Python 3.3, this is equivalent to os.truncate(fd, length).

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.truncate with arguments fd, length.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, Windows.

Changed in version 3.5: Added support for Windows     os.get_blocking(fd, /)

Get the blocking mode of the file descriptor: False if the O_NONBLOCK flag is set, True if the flag is cleared.

See also set_blocking() and [socket.socket.setblocking()](https://docs.python.org/3/library/socket.html#socket.socket.setblocking).

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, Windows.

The function is limited on WASI, see [WebAssembly platforms](https://docs.python.org/3/library/intro.html#wasm-availability) for more information.

On Windows, this function is limited to pipes.

Added in version 3.5.

Changed in version 3.12: Added support for pipes on Windows.     os.grantpt(fd, /)

Grant access to the slave pseudo-terminal device associated with the master pseudo-terminal device to which the file descriptor fd refers. The file descriptor fd is not closed upon failure.

Calls the C standard library function grantpt().

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.

Added in version 3.13.     os.isatty(fd, /)

Return True if the file descriptor fd is open and connected to a tty(-like) device, else False.    os.lockf(fd, cmd, len, /)

Apply, test or remove a POSIX lock on an open file descriptor. fd is an open file descriptor. cmd specifies the command to use - one of F_LOCK, F_TLOCK, F_ULOCK or F_TEST. len specifies the section of the file to lock.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.lockf with arguments fd, cmd, len.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix.

Added in version 3.3.     os.F_LOCK  os.F_TLOCK  os.F_ULOCK  os.F_TEST

Flags that specify what action lockf() will take.

## File Descriptor Operations (cont. 5)

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix.

Added in version 3.3.     os.login_tty(fd, /)

Prepare the tty of which fd is a file descriptor for a new login session. Make the calling process a session leader; make the tty the controlling tty, the stdin, the stdout, and the stderr of the calling process; close fd.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.

Added in version 3.11.     os.lseek(fd, pos, whence, /)

Set the current position of file descriptor fd to position pos, modified by whence, and return the new position in bytes relative to the start of the file. Valid values for whence are:
- SEEK_SET or 0 – set pos relative to the beginning of the file
- SEEK_CUR or 1 – set pos relative to the current file position
- SEEK_END or 2 – set pos relative to the end of the file
- SEEK_DATA – set pos to the next data location, relative to pos
- SEEK_HOLE – set pos to the next data hole, relative to pos

Changed in version 3.3: Add support for SEEK_HOLE and SEEK_DATA.     os.SEEK_SET  os.SEEK_CUR  os.SEEK_END

Parameters to the lseek() function and the [seek()](by-subject/python/3/python-3-library-io.md) method on [file-like objects](https://docs.python.org/3/glossary.html#term-file-object), for whence to adjust the file position indicator.  SEEK_SET

Adjust the file position relative to the beginning of the file.  SEEK_CUR

Adjust the file position relative to the current file position.  SEEK_END

Adjust the file position relative to the end of the file.

Their values are 0, 1, and 2, respectively.    os.SEEK_HOLE  os.SEEK_DATA

Parameters to the lseek() function and the [seek()](by-subject/python/3/python-3-library-io.md) method on [file-like objects](https://docs.python.org/3/glossary.html#term-file-object), for seeking file data and holes on sparsely allocated files.  SEEK_DATA

Adjust the file offset to the next location containing data, relative to the seek position.  SEEK_HOLE
