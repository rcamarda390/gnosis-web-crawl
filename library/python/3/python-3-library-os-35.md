---
title: "os — Miscellaneous operating system interfaces: Files and Directories (cont. 31)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 31)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-34.md
  - by-subject/python/3/python-3-library-os-36.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 31).

## Files and Directories (cont. 31)

Equal to None if STATX_CTIME is missing from stx_mask.    stx_ctime_ns

Time of most recent metadata change expressed in nanoseconds as an integer.

Equal to None if STATX_CTIME is missing from stx_mask.    stx_dev

Identifier of the device on which this file resides.    stx_dev_major

Major number of the device on which this file resides.    stx_dev_minor

Minor number of the device on which this file resides.    stx_dio_mem_align

Direct I/O memory buffer alignment requirement.

Equal to None if STATX_DIOALIGN is missing from stx_mask.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 4.11 with glibc >= 2.28 and build-time kernel userspace API headers >= 6.1.     stx_dio_offset_align

Direct I/O file offset alignment requirement.

Equal to None if STATX_DIOALIGN is missing from stx_mask.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 4.11 with glibc >= 2.28 and build-time kernel userspace API headers >= 6.1.     stx_dio_read_offset_align

Direct I/O file offset alignment requirement for reads.

Equal to None if STATX_DIO_READ_ALIGN is missing from stx_mask.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 4.11 with glibc >= 2.28 and build-time kernel userspace API headers >= 6.14.     stx_gid

Group identifier of the file owner.

Equal to None if STATX_GID is missing from stx_mask.    stx_ino

Inode number.

Equal to None if STATX_INO is missing from stx_mask.    stx_mask

Bitmask of STATX_* constants specifying the information retrieved, which may differ from what was requested.    stx_mnt_id

Mount identifier.

## Files and Directories (cont. 32)

Equal to None if STATX_MNT_ID is missing from stx_mask.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 4.11 with glibc >= 2.28 and build-time kernel userspace API headers >= 5.8.     stx_mode

File mode: file type and file mode bits (permissions).

Equal to None if STATX_TYPE | STATX_MODE is missing from stx_mask.    stx_mtime

Time of most recent content modification expressed in seconds.

Equal to None if STATX_MTIME is missing from stx_mask.    stx_mtime_ns

Time of most recent content modification expressed in nanoseconds as an integer.

Equal to None if STATX_MTIME is missing from stx_mask.    stx_nlink

Number of hard links.

Equal to None if STATX_NLINK is missing from stx_mask.    stx_rdev

Type of device if an inode device.    stx_rdev_major

Major number of the device this file represents.    stx_rdev_minor

Minor number of the device this file represents.    stx_size

Size of the file in bytes, if it is a regular file or a symbolic link. The size of a symbolic link is the length of the pathname it contains, without a terminating null byte.

Equal to None if STATX_SIZE is missing from stx_mask.    stx_subvol

Subvolume identifier.

Equal to None if STATX_SUBVOL is missing from stx_mask.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 4.11 with glibc >= 2.28 and build-time kernel userspace API headers >= 6.10.     stx_uid

User identifier of the file owner.

Equal to None if STATX_UID is missing from stx_mask.

See also

The [statx(2)](https://manpages.debian.org/statx(2)) man page.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 4.11 with glibc >= 2.28.
