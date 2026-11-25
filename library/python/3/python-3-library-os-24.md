---
title: "os — Miscellaneous operating system interfaces: Files and Directories (cont. 9)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 9)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-23.md
  - by-subject/python/3/python-3-library-os-25.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 9).

## Files and Directories (cont. 9)

Volumes are typically represented as a GUID path that looks like \\?\Volume{xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx}\. Files can usually be accessed through a GUID path, permissions allowing. However, users are generally not familiar with them, and so the recommended use of this function is to retrieve mount points using os.listmounts().

May raise [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) if an error occurs collecting the volumes.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.listvolumes with no arguments.

[Availability](https://docs.python.org/3/library/intro.html#availability): Windows

Added in version 3.12.     os.lstat(path, *, dir_fd=None)

Perform the equivalent of an lstat() system call on the given path. Similar to stat(), but does not follow symbolic links. Return a stat_result object.

On platforms that do not support symbolic links, this is an alias for stat().

As of Python 3.3, this is equivalent to os.stat(path, dir_fd=dir_fd, follow_symlinks=False).

This function can also support paths relative to directory descriptors.

See also

The stat() function.

Changed in version 3.2: Added support for Windows 6.0 (Vista) symbolic links.

Changed in version 3.3: Added the dir_fd parameter.

Changed in version 3.6: Accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object).

Changed in version 3.8: On Windows, now opens reparse points that represent another path (name surrogates), including symbolic links and directory junctions. Other kinds of reparse points are resolved by the operating system as for stat().     os.mkdir(path, mode=0o777, *, dir_fd=None)

Create a directory named path with numeric mode mode.

If the directory already exists, [FileExistsError](https://docs.python.org/3/builtins/exceptions.html#FileExistsError) is raised. If a parent directory in the path does not exist, [FileNotFoundError](https://docs.python.org/3/builtins/exceptions.html#FileNotFoundError) is raised.

## Files and Directories (cont. 10)

On some systems, mode is ignored. Where it is used, the current umask value is first masked out. If bits other than the last 9 (i.e. the last 3 digits of the octal representation of the mode) are set, their meaning is platform-dependent. On some platforms, they are ignored and you should call chmod() explicitly to set them.

On Windows, a mode of 0o700 is specifically handled to apply access control to the new directory such that only the current user and administrators have access. Other values of mode are ignored.

This function can also support paths relative to directory descriptors.

It is also possible to create temporary directories; see the [tempfile](by-subject/python/3/python-3-library-tempfile.md) module’s [tempfile.mkdtemp()](by-subject/python/3/python-3-library-tempfile.md) function.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.mkdir with arguments path, mode, dir_fd.

Changed in version 3.3: Added the dir_fd parameter.

Changed in version 3.6: Accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object).

Changed in version 3.13: Windows now handles a mode of 0o700.     os.makedirs(name, mode=0o777, exist_ok=False, *, parent_mode=None)

Recursive directory creation function. Like mkdir(), but makes all intermediate-level directories needed to contain the leaf directory.

The mode parameter is passed to mkdir() for creating the leaf directory; see the mkdir() description for how it is interpreted. To set the file permission bits of any newly created parent directories you can set the umask before invoking makedirs(). The file permission bits of existing parent directories are not changed.

If exist_ok is False (the default), a [FileExistsError](https://docs.python.org/3/builtins/exceptions.html#FileExistsError) is raised if the target directory already exists.
