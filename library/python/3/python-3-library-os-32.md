---
title: "os — Miscellaneous operating system interfaces: Files and Directories (cont. 25)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 25)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-31.md
  - by-subject/python/3/python-3-library-os-33.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 25).

## Files and Directories (cont. 25)

File mode: file type and file mode bits (permissions).    st_ino

Platform dependent, but if non-zero, uniquely identifies the file for a given value of st_dev. Typically:
- the inode number on Unix,
- the [file index](https://msdn.microsoft.com/en-us/library/aa363788) on Windows     st_dev

Identifier of the device on which this file resides.    st_nlink

Number of hard links.    st_uid

User identifier of the file owner.    st_gid

Group identifier of the file owner.    st_size

Size of the file in bytes, if it is a regular file or a symbolic link. The size of a symbolic link is the length of the pathname it contains, without a terminating null byte.

Timestamps:   st_atime

Time of most recent access expressed in seconds.    st_mtime

Time of most recent content modification expressed in seconds.    st_ctime

Time of most recent metadata change expressed in seconds.

Changed in version 3.12: st_ctime is deprecated on Windows. Use st_birthtime for the file creation time. In the future, st_ctime will contain the time of the most recent metadata change, as for other platforms.     st_atime_ns

Time of most recent access expressed in nanoseconds as an integer.

Added in version 3.3.     st_mtime_ns

Time of most recent content modification expressed in nanoseconds as an integer.

Added in version 3.3.     st_ctime_ns

Time of most recent metadata change expressed in nanoseconds as an integer.

Added in version 3.3.

Changed in version 3.12: st_ctime_ns is deprecated on Windows. Use st_birthtime_ns for the file creation time. In the future, st_ctime_ns will contain the time of the most recent metadata change, as for other platforms.     st_birthtime

Time of file creation expressed in seconds. This attribute is not always available, and may raise [AttributeError](https://docs.python.org/3/builtins/exceptions.html#AttributeError).

Changed in version 3.12: st_birthtime is now available on Windows.     st_birthtime_ns

## Files and Directories (cont. 26)

Time of file creation expressed in nanoseconds as an integer. This attribute is not always available, and may raise [AttributeError](https://docs.python.org/3/builtins/exceptions.html#AttributeError).

Added in version 3.12.

Note

The exact meaning and resolution of the st_atime, st_mtime, st_ctime and st_birthtime attributes depend on the operating system and the file system. For example, on Windows systems using the FAT32 file systems, st_mtime has 2-second resolution, and st_atime has only 1-day resolution. See your operating system documentation for details.

Similarly, although st_atime_ns, st_mtime_ns, st_ctime_ns and st_birthtime_ns are always expressed in nanoseconds, many systems do not provide nanosecond precision. On systems that do provide nanosecond precision, the floating-point object used to store st_atime, st_mtime, st_ctime and st_birthtime cannot preserve all of it, and as such will be slightly inexact. If you need the exact timestamps you should always use st_atime_ns, st_mtime_ns, st_ctime_ns and st_birthtime_ns.

On some Unix systems (such as Linux), the following attributes may also be available:   st_blocks

Number of 512-byte blocks allocated for file. This may be smaller than st_size/512 when the file has holes.    st_blksize

“Preferred” blocksize for efficient file system I/O. Writing to a file in smaller chunks may cause an inefficient read-modify-rewrite.    st_rdev

Type of device if an inode device.    st_flags

User defined flags for file.
