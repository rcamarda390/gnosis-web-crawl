---
title: "os — Miscellaneous operating system interfaces: Files and Directories (cont. 33)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 33)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-35.md
  - by-subject/python/3/python-3-library-os-37.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 33).

## Files and Directories (cont. 33)

Added in version 3.15.     os.STATX_TYPE  os.STATX_MODE  os.STATX_NLINK  os.STATX_UID  os.STATX_GID  os.STATX_ATIME  os.STATX_MTIME  os.STATX_CTIME  os.STATX_INO  os.STATX_SIZE  os.STATX_BLOCKS  os.STATX_BASIC_STATS  os.STATX_BTIME  os.STATX_MNT_ID  os.STATX_DIOALIGN  os.STATX_MNT_ID_UNIQUE  os.STATX_SUBVOL  os.STATX_WRITE_ATOMIC  os.STATX_DIO_READ_ALIGN

Bitflags for use in the mask parameter to os.statx(). Some of these flags may be available even when their corresponding members in statx_result are not available.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 4.11 with glibc >= 2.28.

Added in version 3.15.     os.AT_STATX_FORCE_SYNC

A flag for the os.statx() function. Requests that the kernel return up-to-date information even when doing so is expensive (for example, requiring a round trip to the server for a file on a network filesystem).

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 4.11 with glibc >= 2.28.

Added in version 3.15.     os.AT_STATX_DONT_SYNC

A flag for the os.statx() function. Requests that the kernel return cached information if possible.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 4.11 with glibc >= 2.28.

Added in version 3.15.     os.AT_STATX_SYNC_AS_STAT

A flag for the os.statx() function. This flag is defined as 0, so it has no effect, but it can be used to explicitly indicate neither AT_STATX_FORCE_SYNC nor AT_STATX_DONT_SYNC is being passed. In the absence of the other two flags, the kernel will generally return information as fresh as os.stat() would return.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 4.11 with glibc >= 2.28.

Added in version 3.15.     os.AT_NO_AUTOMOUNT

## Files and Directories (cont. 34)

If the final component of a path is an automount point, operate on the automount point instead of performing the automount. On Linux, os.stat(), os.fstat() and os.lstat() always behave this way.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux.

Added in version 3.15.     os.statvfs(path)

Perform a [statvfs(3)](https://manpages.debian.org/statvfs(3)) system call on the given path. The return value is a statvfs_result whose attributes describe the filesystem on the given path and correspond to the members of the statvfs structure.

This function can support specifying a file descriptor.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix.

Changed in version 3.3: Added support for specifying path as an open file descriptor.

Changed in version 3.6: Accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object).     class os.statvfs_result

Filesystem statistics returned by os.statvfs() and os.fstatvfs(). See [statvfs(3)](https://manpages.debian.org/statvfs(3)) for more details.   f_bsize

Block size.    f_frsize

Fragment size.    f_blocks

Number of f_frsize sized blocks the filesystem can contain.    f_bfree

Number of free blocks.    f_bavail

Number of free blocks for unprivileged users.    f_files

Number of file entries, inodes, the filesystem can contain.    f_ffree

Number of free files entries.    f_favail

Number of free file entries for unprivileged users.    f_flag

Bit-mask of mount flags. The following flags are defined: ST_RDONLY, ST_NOSUID, ST_NODEV, ST_NOEXEC, ST_SYNCHRONOUS, ST_MANDLOCK, ST_WRITE, ST_APPEND, ST_IMMUTABLE, ST_NOATIME, ST_NODIRATIME, and ST_RELATIME.    f_namemax
