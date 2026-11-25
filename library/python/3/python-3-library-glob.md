---
title: "glob — Unix style pathname pattern expansion"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/glob.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use glob — Unix style pathname pattern expansion."
relates_to:
  - by-subject/python/3/python-3-library-glob-2.md
---

# glob — Unix style pathname pattern expansion

> Source: https://docs.python.org/3/library/glob.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use glob — Unix style pathname pattern expansion.

Source code: [Lib/glob.py](https://github.com/python/cpython/tree/3.15/Lib/glob.py)

The glob module finds pathnames using pattern matching rules similar to the Unix shell. No tilde expansion is done, but *, ?, and character ranges expressed with [] will be correctly matched. This is done by using the [os.scandir()](by-subject/python/3/python-3-library-os.md) and [fnmatch.fnmatch()](https://docs.python.org/3/library/fnmatch.html#fnmatch.fnmatch) functions in concert, and not by actually invoking a subshell.

Note

The pathnames are returned in no particular order. If you need a specific order, sort the results.

By default, files beginning with a dot (.) can only be matched by patterns that also start with a dot, unlike [fnmatch.fnmatch()](https://docs.python.org/3/library/fnmatch.html#fnmatch.fnmatch) or [pathlib.Path.glob()](by-subject/python/3/python-3-library-pathlib.md). For tilde and shell variable expansion, use [os.path.expanduser()](https://docs.python.org/3/library/os.path.html#os.path.expanduser) and [os.path.expandvars()](https://docs.python.org/3/library/os.path.html#os.path.expandvars).

For a literal match, wrap the meta-characters in brackets. For example, '[?]' matches the character '?'.

The glob module defines the following functions:   glob.glob(pathname, *, root_dir=None, dir_fd=None, recursive=False, include_hidden=False)

Return a possibly empty list of path names that match pathname, which must be a string containing a path specification. pathname can be either absolute (like /usr/src/Python-1.5/Makefile) or relative (like ../../Tools/*/*.gif), and can contain shell-style wildcards. Broken symlinks are included in the results (as in the shell). Whether or not the results are sorted depends on the file system. If a file that satisfies conditions is removed or added during the call of this function, whether a path name for that file will be included is unspecified.

## glob — Unix style pathname pattern expansion (continued 1)

If root_dir is not None, it should be a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object) specifying the root directory for searching. It has the same effect on glob() as changing the current directory before calling it. If pathname is relative, the result will contain paths relative to root_dir.

This function can support [paths relative to directory descriptors](by-subject/python/3/python-3-library-os.md) with the dir_fd parameter.

If recursive is true, the pattern “**” will match any files and zero or more directories, subdirectories and symbolic links to directories. If the pattern is followed by an [os.sep](by-subject/python/3/python-3-library-os.md) or [os.altsep](by-subject/python/3/python-3-library-os.md) then files will not match.

If include_hidden is true, wildcards can match path segments that begin with a dot (.).

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) glob.glob with arguments pathname, recursive.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) glob.glob/2 with arguments pathname, recursive, root_dir, dir_fd.

Note

Using the “**” pattern in large directory trees may consume an inordinate amount of time.

Note

This function may return duplicate path names if pathname contains multiple “**” patterns and recursive is true.

Note

Any [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) exceptions raised from scanning the filesystem are suppressed. This includes [PermissionError](https://docs.python.org/3/builtins/exceptions.html#PermissionError) when accessing directories without read permission.

Changed in version 3.5: Support for recursive globs using “**”.

Changed in version 3.10: Added the root_dir and dir_fd parameters.

Changed in version 3.11: Added the include_hidden parameter.     glob.iglob(pathname, *, root_dir=None, dir_fd=None, recursive=False, include_hidden=False)

Return an [iterator](https://docs.python.org/3/glossary.html#term-iterator) which yields the same values as glob() without actually storing them all simultaneously.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) glob.glob with arguments pathname, recursive.
