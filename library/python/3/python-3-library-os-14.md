---
title: "os — Miscellaneous operating system interfaces: File Descriptor Operations (cont. 8)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: File Descriptor Operations (cont. 8)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-13.md
  - by-subject/python/3/python-3-library-os-15.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: File Descriptor Operations (cont. 8).

## File Descriptor Operations (cont. 8)

Create a pipe. Return a pair of file descriptors (r, w) usable for reading and writing, respectively. The new file descriptor is non-inheritable.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, Windows.

Changed in version 3.4: The new file descriptors are now non-inheritable.     os.pipe2(flags, /)

Create a pipe with flags set atomically. flags can be constructed by ORing together one or more of these values: O_NONBLOCK, O_CLOEXEC. Return a pair of file descriptors (r, w) usable for reading and writing, respectively.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, macOS >= 27.0, not WASI, not iOS.

Added in version 3.3.     os.posix_fallocate(fd, offset, len, /)

Ensures that enough disk space is allocated for the file specified by fd starting from offset and continuing for len bytes.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not macOS, not iOS.

Added in version 3.3.     os.posix_fadvise(fd, offset, len, advice, /)

Announces an intention to access data in a specific pattern thus allowing the kernel to make optimizations. The advice applies to the region of the file specified by fd starting at offset and continuing for len bytes. advice is one of POSIX_FADV_NORMAL, POSIX_FADV_SEQUENTIAL, POSIX_FADV_RANDOM, POSIX_FADV_NOREUSE, POSIX_FADV_WILLNEED or POSIX_FADV_DONTNEED.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not macOS, not iOS.

Added in version 3.3.     os.POSIX_FADV_NORMAL  os.POSIX_FADV_SEQUENTIAL  os.POSIX_FADV_RANDOM  os.POSIX_FADV_NOREUSE  os.POSIX_FADV_WILLNEED  os.POSIX_FADV_DONTNEED

Flags that can be used in advice in posix_fadvise() that specify the access pattern that is likely to be used.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix.

Added in version 3.3.     os.pread(fd, n, offset, /)

## File Descriptor Operations (cont. 9)

Read at most n bytes from file descriptor fd at a position of offset, leaving the file offset unchanged.

Return a bytestring containing the bytes read. If the end of the file referred to by fd has been reached, an empty bytes object is returned.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix.

Added in version 3.3.     os.posix_openpt(oflag, /)

Open and return a file descriptor for a master pseudo-terminal device.

Calls the C standard library function posix_openpt(). The oflag argument is used to set file status flags and file access modes as specified in the manual page of posix_openpt() of your system.

The returned file descriptor is non-inheritable. If the value O_CLOEXEC is available on the system, it is added to oflag.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.

Added in version 3.13.     os.preadv(fd, buffers, offset, flags=0, /)

Read from a file descriptor fd at a position of offset into mutable [bytes-like objects](https://docs.python.org/3/glossary.html#term-bytes-like-object) buffers, leaving the file offset unchanged. Transfer data into each buffer until it is full and then move on to the next buffer in the sequence to hold the rest of the data.

The flags argument contains a bitwise OR of zero or more of the following flags:
- RWF_HIPRI
- RWF_NOWAIT
- RWF_DONTCACHE

Return the total number of bytes actually read which can be less than the total capacity of all the objects.

The operating system may set a limit (sysconf() value 'SC_IOV_MAX') on the number of buffers that can be used.

Combine the functionality of os.readv() and os.pread().

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix.

Using flags requires Linux >= 4.6.

Added in version 3.7.     os.RWF_NOWAIT
