---
title: "os — Miscellaneous operating system interfaces: Files and Directories (cont. 13)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 13)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-25.md
  - by-subject/python/3/python-3-library-os-27.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 13).

## Files and Directories (cont. 13)

Added in version 3.15.     os.pathconf(path, name)

Return system configuration information relevant to a named file. name specifies the configuration value to retrieve; it may be a string which is the name of a defined system value; these names are specified in a number of standards (POSIX.1, Unix 95, Unix 98, and others). Some platforms define additional names as well. The names known to the host operating system are given in the pathconf_names dictionary. For configuration variables not included in that mapping, passing an integer for name is also accepted.

If name is a string and is not known, [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) is raised. If a specific value for name is not supported by the host system, even if it is included in pathconf_names, an [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) is raised with [errno.EINVAL](https://docs.python.org/3/library/errno.html#errno.EINVAL) for the error number.

This function can support specifying a file descriptor.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix.

Changed in version 3.6: Accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object).     os.pathconf_names

Dictionary mapping names accepted by pathconf() and fpathconf() to the integer values defined for those names by the host operating system. This can be used to determine the set of names known to the system.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix.     os.readlink(path, *, dir_fd=None)

Return a string representing the path to which the symbolic link points. The result may be either an absolute or relative pathname; if it is relative, it may be converted to an absolute pathname using os.path.join(os.path.dirname(path), result).

If the path is a string object (directly or indirectly through a PathLike interface), the result will also be a string object, and the call may raise a UnicodeDecodeError. If the path is a bytes object (direct or indirectly), the result will be a bytes object.

## Files and Directories (cont. 14)

This function can also support paths relative to directory descriptors.

When trying to resolve a path that may contain links, use [realpath()](https://docs.python.org/3/library/os.path.html#os.path.realpath) to properly handle recursion and platform differences.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, Windows.

Changed in version 3.2: Added support for Windows 6.0 (Vista) symbolic links.

Changed in version 3.3: Added the dir_fd parameter.

Changed in version 3.6: Accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object) on Unix.

Changed in version 3.8: Accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object) and a bytes object on Windows.

Added support for directory junctions, and changed to return the substitution path (which typically includes \\?\ prefix) rather than the optional “print name” field that was previously returned.     os.remove(path, *, dir_fd=None)

Remove (delete) the file path. If path is a directory, an [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) is raised. Use rmdir() to remove directories. If the file does not exist, a [FileNotFoundError](https://docs.python.org/3/builtins/exceptions.html#FileNotFoundError) is raised.

This function can support paths relative to directory descriptors.

On Windows, attempting to remove a file that is in use causes an exception to be raised; on Unix, the directory entry is removed but the storage allocated to the file is not made available until the original file is no longer in use.

This function is semantically identical to unlink().

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.remove with arguments path, dir_fd.

Changed in version 3.3: Added the dir_fd parameter.

Changed in version 3.6: Accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object).     os.removedirs(name)
