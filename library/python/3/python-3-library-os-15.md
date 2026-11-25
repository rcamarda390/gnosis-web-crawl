---
title: "os — Miscellaneous operating system interfaces: File Descriptor Operations (cont. 10)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: File Descriptor Operations (cont. 10)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-14.md
  - by-subject/python/3/python-3-library-os-16.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: File Descriptor Operations (cont. 10).

## File Descriptor Operations (cont. 10)

Do not wait for data which is not immediately available. If this flag is specified, the system call will return instantly if it would have to read data from the backing storage or wait for a lock.

If some data was successfully read, it will return the number of bytes read. If no bytes were read, it will return -1 and set errno to [errno.EAGAIN](https://docs.python.org/3/library/errno.html#errno.EAGAIN).

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 4.14.

Added in version 3.7.     os.RWF_HIPRI

High priority read/write. Allows block-based filesystems to use polling of the device, which provides lower latency, but may use additional resources.

Currently, on Linux, this feature is usable only on a file descriptor opened using the O_DIRECT flag.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 4.6.

Added in version 3.7.     os.RWF_DONTCACHE

Use uncached buffered IO.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 6.14

Added in version 3.15.     os.RWF_ATOMIC

Write data atomically. Requires alignment to the device’s atomic write unit.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 6.11

Added in version 3.15.     os.ptsname(fd, /)

Return the name of the slave pseudo-terminal device associated with the master pseudo-terminal device to which the file descriptor fd refers. The file descriptor fd is not closed upon failure.

Calls the reentrant C standard library function ptsname_r() if it is available; otherwise, the C standard library function ptsname(), which is not guaranteed to be thread-safe, is called.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.

Added in version 3.13.     os.pwrite(fd, str, offset, /)

Write the bytestring in str to file descriptor fd at position of offset, leaving the file offset unchanged.

Return the number of bytes actually written.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix.

Added in version 3.3.     os.pwritev(fd, buffers, offset, flags=0, /)

## File Descriptor Operations (cont. 11)

Write the buffers contents to file descriptor fd at an offset offset, leaving the file offset unchanged. buffers must be a sequence of [bytes-like objects](https://docs.python.org/3/glossary.html#term-bytes-like-object). Buffers are processed in array order. Entire contents of the first buffer is written before proceeding to the second, and so on.

The flags argument contains a bitwise OR of zero or more of the following flags:
- RWF_DSYNC
- RWF_SYNC
- RWF_APPEND
- RWF_DONTCACHE
- RWF_ATOMIC

Return the total number of bytes actually written.

The operating system may set a limit (sysconf() value 'SC_IOV_MAX') on the number of buffers that can be used.

Combine the functionality of os.writev() and os.pwrite().

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix.

Using flags requires Linux >= 4.6.

Added in version 3.7.     os.RWF_DSYNC

Provide a per-write equivalent of the O_DSYNC os.open() flag. This flag effect applies only to the data range written by the system call.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 4.7.

Added in version 3.7.     os.RWF_SYNC

Provide a per-write equivalent of the O_SYNC os.open() flag. This flag effect applies only to the data range written by the system call.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 4.7.

Added in version 3.7.     os.RWF_APPEND

Provide a per-write equivalent of the O_APPEND os.open() flag. This flag is meaningful only for os.pwritev(), and its effect applies only to the data range written by the system call. The offset argument does not affect the write operation; the data is always appended to the end of the file. However, if the offset argument is -1, the current file offset is updated.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 4.16.

Added in version 3.10.     os.read(fd, n, /)
