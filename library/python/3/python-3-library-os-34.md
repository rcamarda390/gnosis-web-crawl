---
title: "os — Miscellaneous operating system interfaces: Files and Directories (cont. 29)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 29)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-33.md
  - by-subject/python/3/python-3-library-os-35.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 29).

## Files and Directories (cont. 29)

path is a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object) or an open file descriptor. mask is a combination of the module-level STATX_* constants specifying the information to retrieve. flags is a combination of the module-level AT_STATX_* constants and/or AT_NO_AUTOMOUNT. Returns a statx_result object whose stx_mask attribute specifies the information actually retrieved (which may differ from mask).

This function supports specifying a file descriptor, paths relative to directory descriptors, and not following symlinks.

See also

The [statx(2)](https://manpages.debian.org/statx(2)) man page.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 4.11 with glibc >= 2.28.

Added in version 3.15.     class os.statx_result

Information about a file returned by os.statx().

statx_result has the following attributes:   stx_atime

Time of most recent access expressed in seconds.

Equal to None if STATX_ATIME is missing from stx_mask.    stx_atime_ns

Time of most recent access expressed in nanoseconds as an integer.

Equal to None if STATX_ATIME is missing from stx_mask.    stx_atomic_write_segments_max

Maximum iovecs for direct I/O with torn-write protection.

Equal to None if STATX_WRITE_ATOMIC is missing from stx_mask.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 4.11 with glibc >= 2.28 and build-time kernel userspace API headers >= 6.11.     stx_atomic_write_unit_max

Maximum size for direct I/O with torn-write protection.

Equal to None if STATX_WRITE_ATOMIC is missing from stx_mask.

## Files and Directories (cont. 30)

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 4.11 with glibc >= 2.28 and build-time kernel userspace API headers >= 6.11.     stx_atomic_write_unit_max_opt

Maximum optimized size for direct I/O with torn-write protection.

Equal to None if STATX_WRITE_ATOMIC is missing from stx_mask.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 4.11 with glibc >= 2.28 and build-time kernel userspace API headers >= 6.16.     stx_atomic_write_unit_min

Minimum size for direct I/O with torn-write protection.

Equal to None if STATX_WRITE_ATOMIC is missing from stx_mask.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 4.11 with glibc >= 2.28 and build-time kernel userspace API headers >= 6.11.     stx_attributes

Bitmask of [STATX_ATTR_*](https://docs.python.org/3/library/stat.html#stat.STATX_ATTR_COMPRESSED) constants specifying the attributes of this file.    stx_attributes_mask

A mask indicating which bits in stx_attributes are supported by the VFS and the filesystem.    stx_blksize

“Preferred” blocksize for efficient file system I/O. Writing to a file in smaller chunks may cause an inefficient read-modify-rewrite.    stx_blocks

Number of 512-byte blocks allocated for file. This may be smaller than stx_size/512 when the file has holes.

Equal to None if STATX_BLOCKS is missing from stx_mask.    stx_btime

Time of file creation expressed in seconds.

Equal to None if STATX_BTIME is missing from stx_mask.    stx_btime_ns

Time of file creation expressed in nanoseconds as an integer.

Equal to None if STATX_BTIME is missing from stx_mask.    stx_ctime

Time of most recent metadata change expressed in seconds.
