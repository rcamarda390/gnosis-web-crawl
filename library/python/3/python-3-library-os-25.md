---
title: "os — Miscellaneous operating system interfaces: Files and Directories (cont. 11)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 11)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-24.md
  - by-subject/python/3/python-3-library-os-26.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 11).

## Files and Directories (cont. 11)

If parent_mode is not None, it is used as the mode for any newly-created, intermediate-level directories. Like mode, it is combined with the process’s umask value; see the mkdir() description. Otherwise, intermediate directories are created with the default mode, which is also subject to the umask.

Note

makedirs() will become confused if the path elements to create include pardir (eg. “..” on UNIX systems).

This function handles UNC paths correctly.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.mkdir with arguments path, mode, dir_fd.

Changed in version 3.2: Added the exist_ok parameter.

Changed in version 3.4.1: Before Python 3.4.1, if exist_ok was True and the directory existed, makedirs() would still raise an error if mode did not match the mode of the existing directory. Since this behavior was impossible to implement safely, it was removed in Python 3.4.1. See [bpo-21082](https://bugs.python.org/issue?@action=redirect&bpo=21082).

Changed in version 3.6: Accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object).

Changed in version 3.7: The mode argument no longer affects the file permission bits of newly created intermediate-level directories.

Added in version 3.15: The parent_mode parameter. To match the behavior from Python 3.6 and earlier (where mode was applied to all created directories), pass parent_mode=mode.     os.mkfifo(path, mode=0o666, *, dir_fd=None)

Create a FIFO (a named pipe) named path with numeric mode mode. The current umask value is first masked out from the mode.

This function can also support paths relative to directory descriptors.

## Files and Directories (cont. 12)

FIFOs are pipes that can be accessed like regular files. FIFOs exist until they are deleted (for example with os.unlink()). Generally, FIFOs are used as rendezvous between “client” and “server” type processes: the server opens the FIFO for reading, and the client opens it for writing. Note that mkfifo() doesn’t open the FIFO — it just creates the rendezvous point.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.

Changed in version 3.3: Added the dir_fd parameter.

Changed in version 3.6: Accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object).     os.mknod(path, mode=0o600, device=0, *, dir_fd=None)

Create a filesystem node (file, device special file or named pipe) named path. mode specifies both the permissions to use and the type of node to be created, being combined (bitwise OR) with one of [stat.S_IFREG](https://docs.python.org/3/library/stat.html#stat.S_IFREG), [stat.S_IFCHR](https://docs.python.org/3/library/stat.html#stat.S_IFCHR), [stat.S_IFBLK](https://docs.python.org/3/library/stat.html#stat.S_IFBLK), and [stat.S_IFIFO](https://docs.python.org/3/library/stat.html#stat.S_IFIFO). For stat.S_IFCHR and stat.S_IFBLK, device defines the newly created device special file (probably using os.makedev()), otherwise it is ignored.

This function can also support paths relative to directory descriptors.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.

Changed in version 3.3: Added the dir_fd parameter.

Changed in version 3.6: Accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object).     os.major(device, /)

Extract the device major number from a raw device number (usually the st_dev or st_rdev field from stat).    os.minor(device, /)

Extract the device minor number from a raw device number (usually the st_dev or st_rdev field from stat).    os.makedev(major, minor, /)

Compose a raw device number from the major and minor device numbers.    os.NODEV

Non-existent device.
