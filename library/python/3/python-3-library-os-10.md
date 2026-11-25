---
title: "os — Miscellaneous operating system interfaces: File Descriptor Operations"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: File Descriptor Operations."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-9.md
  - by-subject/python/3/python-3-library-os-11.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: File Descriptor Operations.

## File Descriptor Operations

These functions operate on I/O streams referenced using file descriptors.

File descriptors are small integers corresponding to a file that has been opened by the current process. For example, standard input is usually file descriptor 0, standard output is 1, and standard error is 2. Further files opened by a process will then be assigned 3, 4, 5, and so forth. The name “file descriptor” is slightly deceptive; on Unix platforms, sockets and pipes are also referenced by file descriptors.

The [fileno()](by-subject/python/3/python-3-library-io.md) method can be used to obtain the file descriptor associated with a [file object](https://docs.python.org/3/glossary.html#term-file-object) when required. Note that using the file descriptor directly will bypass the file object methods, ignoring aspects such as internal buffering of data.   os.close(fd)

Close file descriptor fd.

Note

This function is intended for low-level I/O and must be applied to a file descriptor as returned by os.open() or pipe(). To close a “file object” returned by the built-in function [open()](https://docs.python.org/3/builtins/functions.html#open) or by popen() or fdopen(), use its [close()](by-subject/python/3/python-3-library-io.md) method.     os.closerange(fd_low, fd_high, /)

Close all file descriptors from fd_low (inclusive) to fd_high (exclusive), ignoring errors. Equivalent to (but much faster than):

```
for fd in range(fd_low, fd_high):
    try:
        os.close(fd)
    except OSError:
        pass

```

     os.copy_file_range(src, dst, count, offset_src=None, offset_dst=None)

Copy count bytes from file descriptor src, starting from offset offset_src, to file descriptor dst, starting from offset offset_dst. If offset_src is None, then src is read from the current position; respectively for offset_dst.

## File Descriptor Operations (cont. 1)

In Linux kernel older than 5.3, the files pointed to by src and dst must reside in the same filesystem, otherwise an [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) is raised with [errno](https://docs.python.org/3/builtins/exceptions.html#OSError.errno) set to [errno.EXDEV](https://docs.python.org/3/library/errno.html#errno.EXDEV).

This copy is done without the additional cost of transferring data from the kernel to user space and then back into the kernel. Additionally, some filesystems could implement extra optimizations, such as the use of reflinks (i.e., two or more inodes that share pointers to the same copy-on-write disk blocks; supported file systems include btrfs and XFS) and server-side copy (in the case of NFS).

The function copies bytes between two file descriptors. Text options, like the encoding and the line ending, are ignored.

The return value is the amount of bytes copied. This could be less than the amount requested.

Note

On Linux, os.copy_file_range() should not be used for copying a range of a pseudo file from a special filesystem like procfs and sysfs. It will always copy no bytes and return 0 as if the file was empty because of a known Linux kernel issue.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 4.5 with glibc >= 2.27.

Added in version 3.8.     os.device_encoding(fd)

Return a string describing the encoding of the device associated with fd if it is connected to a terminal; else return [None](https://docs.python.org/3/builtins/constants.html#None).

On Unix, if the Python UTF-8 Mode is enabled, return 'UTF-8' rather than the device encoding.

Changed in version 3.10: On Unix, the function now implements the Python UTF-8 Mode.     os.dup(fd, /)

Return a duplicate of file descriptor fd. The new file descriptor is non-inheritable.

On Windows, when duplicating a standard stream (0: stdin, 1: stdout, 2: stderr), the new file descriptor is inheritable.

[Availability](https://docs.python.org/3/library/intro.html#availability): not WASI.
