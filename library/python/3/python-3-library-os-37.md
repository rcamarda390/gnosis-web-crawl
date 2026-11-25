---
title: "os — Miscellaneous operating system interfaces: Files and Directories (cont. 35)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 35)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-36.md
  - by-subject/python/3/python-3-library-os-38.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 35).

## Files and Directories (cont. 35)

Filesystem max filename length. OS specific limitations such as [Windows MAX_PATH](https://docs.python.org/3/using/windows.html#max-path) and those described in Linux [pathname(7)](https://manpages.debian.org/pathname(7)) may exist.    f_fsid

Filesystem ID.

Added in version 3.7.

The following flags are used in statvfs_result.f_flag.   os.ST_RDONLY

Read-only filesystem.

Added in version 3.2.     os.ST_NOSUID

Setuid/setgid bits are disabled or not supported.

Added in version 3.2.     os.ST_NODEV

Disallow access to device special files.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux.

Added in version 3.4.     os.ST_NOEXEC

Disallow program execution.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux.

Added in version 3.4.     os.ST_SYNCHRONOUS

Writes are synced at once.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux.

Added in version 3.4.     os.ST_MANDLOCK

Allow mandatory locks on an FS.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux.

Added in version 3.4.     os.ST_WRITE

Write on file/directory/symlink.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux.

Added in version 3.4.     os.ST_APPEND

Append-only file.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux.

Added in version 3.4.     os.ST_IMMUTABLE

Immutable file.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux.

Added in version 3.4.     os.ST_NOATIME

Do not update access times.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux.

Added in version 3.4.     os.ST_NODIRATIME

Do not update directory access times.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux.

Added in version 3.4.     os.ST_RELATIME

Update atime relative to mtime/ctime.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux.

Added in version 3.4.     os.supports_dir_fd

## Files and Directories (cont. 36)

A [set](https://docs.python.org/3/builtins/stdtypes.html#set) object indicating which functions in the os module accept an open file descriptor for their dir_fd parameter. Different platforms provide different features, and the underlying functionality Python uses to implement the dir_fd parameter is not available on all platforms Python supports. For consistency’s sake, functions that may support dir_fd always allow specifying the parameter, but will throw an exception if the functionality is used when it’s not locally available. (Specifying None for dir_fd is always supported on all platforms.)

To check whether a particular function accepts an open file descriptor for its dir_fd parameter, use the in operator on supports_dir_fd. As an example, this expression evaluates to True if os.stat() accepts open file descriptors for dir_fd on the local platform:

```
os.stat in os.supports_dir_fd

```

Currently dir_fd parameters only work on Unix platforms; none of them work on Windows.

Added in version 3.3.     os.supports_effective_ids

A [set](https://docs.python.org/3/builtins/stdtypes.html#set) object indicating whether os.access() permits specifying True for its effective_ids parameter on the local platform. (Specifying False for effective_ids is always supported on all platforms.) If the local platform supports it, the collection will contain os.access(); otherwise it will be empty.

This expression evaluates to True if os.access() supports effective_ids=True on the local platform:

```
os.access in os.supports_effective_ids

```

Currently effective_ids is only supported on Unix platforms; it does not work on Windows.

Added in version 3.3.     os.supports_fd
