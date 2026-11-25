---
title: "os — Miscellaneous operating system interfaces: Files and Directories (cont. 27)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 27)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-32.md
  - by-subject/python/3/python-3-library-os-34.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 27).

## Files and Directories (cont. 27)

On other Unix systems (such as FreeBSD), the following attributes may be available (but may be only filled out if root tries to use them):   st_gen

File generation number.

On Solaris and derivatives, the following attributes may also be available:   st_fstype

String that uniquely identifies the type of the filesystem that contains the file.

On Windows systems, the following attributes are also available:   st_file_attributes

Windows file attributes: dwFileAttributes member of the BY_HANDLE_FILE_INFORMATION structure returned by GetFileInformationByHandle(). See the FILE_ATTRIBUTE_* <stat.FILE_ATTRIBUTE_ARCHIVE> constants in the [stat](https://docs.python.org/3/library/stat.html#module-stat) module.

Added in version 3.5.     st_reparse_tag

When st_file_attributes has the [FILE_ATTRIBUTE_REPARSE_POINT](https://docs.python.org/3/library/stat.html#stat.FILE_ATTRIBUTE_REPARSE_POINT) set, this field contains the tag identifying the type of reparse point. See the [IO_REPARSE_TAG_*](https://docs.python.org/3/library/stat.html#stat.IO_REPARSE_TAG_SYMLINK) constants in the [stat](https://docs.python.org/3/library/stat.html#module-stat) module.

The standard module [stat](https://docs.python.org/3/library/stat.html#module-stat) defines functions and constants that are useful for extracting information from a stat structure. (On Windows, some items are filled with dummy values.)

For backward compatibility, a stat_result instance is also accessible as a tuple of at least 10 integers giving the most important (and portable) members of the stat structure, in the order st_mode, st_ino, st_dev, st_nlink, st_uid, st_gid, st_size, st_atime, st_mtime, st_ctime. More items may be added at the end by some implementations. For compatibility with older Python versions, accessing stat_result as a tuple always returns integers.

## Files and Directories (cont. 28)

Changed in version 3.5: Windows now returns the file index as st_ino when available.

Changed in version 3.7: Added the st_fstype member to Solaris/derivatives.

Changed in version 3.8: Added the st_reparse_tag member on Windows.

Changed in version 3.8: On Windows, the st_mode member now identifies special files as [S_IFCHR](https://docs.python.org/3/library/stat.html#stat.S_IFCHR), [S_IFIFO](https://docs.python.org/3/library/stat.html#stat.S_IFIFO) or [S_IFBLK](https://docs.python.org/3/library/stat.html#stat.S_IFBLK) as appropriate.

Changed in version 3.12: On Windows, st_ctime is deprecated. Eventually, it will contain the last metadata change time, for consistency with other platforms, but for now still contains creation time. Use st_birthtime for the creation time.

On Windows, st_ino may now be up to 128 bits, depending on the file system. Previously it would not be above 64 bits, and larger file identifiers would be arbitrarily packed.

On Windows, st_rdev no longer returns a value. Previously it would contain the same as st_dev, which was incorrect.

Added the st_birthtime member on Windows.     os.statx(path, mask, *, flags=0, dir_fd=None, follow_symlinks=True)

Get the status of a file or file descriptor by performing a statx() system call on the given path.
