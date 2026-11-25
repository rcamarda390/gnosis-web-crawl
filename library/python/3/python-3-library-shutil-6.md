---
title: "shutil — High-level file operations: Directory and files operations   shutil.copyfileobj(fsrc, fdst[, length]) (cont. 9)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/shutil.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use shutil — High-level file operations: Directory and files operations   shutil.copyfileobj(fsrc, fdst[, length]) (cont. 9)."
relates_to:
  - by-subject/python/3/python-3-library-shutil.md
  - by-subject/python/3/python-3-library-shutil-5.md
  - by-subject/python/3/python-3-library-shutil-7.md
---

# shutil — High-level file operations

> Source: https://docs.python.org/3/library/shutil.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use shutil — High-level file operations: Directory and files operations   shutil.copyfileobj(fsrc, fdst[, length]) (cont. 9).

## Directory and files operations   shutil.copyfileobj(fsrc, fdst[, length]) (cont. 9)

Changed in version 3.9: Accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object) for both src and dst.     shutil.disk_usage(path)

Return disk usage statistics about the given path as a [named tuple](https://docs.python.org/3/glossary.html#term-named-tuple) with the attributes total, used and free, which are the amount of total, used and free space, in bytes. path may be a file or a directory.

Note

On Unix filesystems, path must point to a path within a mounted filesystem partition. On those platforms, CPython doesn’t attempt to retrieve disk usage information from non-mounted filesystems.

Added in version 3.3.

Changed in version 3.8: On Windows, path can now be a file or directory.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, Windows.     shutil.chown(path, user=None, group=None, *, dir_fd=None, follow_symlinks=True)

Change owner user and/or group of the given path.

user can be a system user name or a uid; the same applies to group. At least one argument is required.

See also [os.chown()](by-subject/python/3/python-3-library-os.md), the underlying function.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) shutil.chown with arguments path, user, group.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix.

Added in version 3.3.

Changed in version 3.13: Added dir_fd and follow_symlinks parameters.     shutil.which(cmd, mode=os.F_OK | os.X_OK, path=None)

Return the path to an executable which would be run if the given cmd was called. If no cmd would be called, return None.

mode is a permission mask passed to [os.access()](by-subject/python/3/python-3-library-os.md), by default determining if the file exists and is executable.

path is a “PATH string” specifying the directories to look in, delimited by [os.pathsep](by-subject/python/3/python-3-library-os.md). When no path is specified, the PATH environment variable is read from [os.environ](by-subject/python/3/python-3-library-os.md), falling back to [os.defpath](by-subject/python/3/python-3-library-os.md) if it is not set.

## Directory and files operations   shutil.copyfileobj(fsrc, fdst[, length]) (cont. 10)

If cmd contains a directory component, which() only checks the specified path directly and does not search the directories listed in path or in the system’s PATH environment variable.

On Windows, the current directory is prepended to the path if mode does not include os.X_OK. When the mode does include os.X_OK, the Windows API NeedCurrentDirectoryForExePathW will be consulted to determine if the current directory should be prepended to path. To avoid consulting the current working directory for executables: set the environment variable NoDefaultCurrentDirectoryInExePath.

Also on Windows, the PATHEXT environment variable is used to resolve commands that may not already include an extension. For example, if you call shutil.which("python"), which() will search PATHEXT to know that it should look for python.exe within the path directories. For example, on Windows:

```
>>> shutil.which("python")
'C:\\Python33\\python.EXE'

```

This is also applied when cmd is a path that contains a directory component:

```
>>> shutil.which("C:\\Python33\\python")
'C:\\Python33\\python.EXE'

```

Added in version 3.3.

Changed in version 3.8: The [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes) type is now accepted. If cmd type is bytes, the result type is also bytes.

Changed in version 3.12: On Windows, the current directory is no longer prepended to the search path if mode includes os.X_OK and WinAPI NeedCurrentDirectoryForExePathW(cmd) is false, else the current directory is prepended even if it is already in the search path; PATHEXT is used now even when cmd includes a directory component or ends with an extension that is in PATHEXT; and filenames that have no extension can now be found.     exception shutil.Error

Subclass of [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) collecting exceptions raised during a multi-file operation. For copytree(), the exception argument is a list of 3-tuples (srcname, dstname, exception).
