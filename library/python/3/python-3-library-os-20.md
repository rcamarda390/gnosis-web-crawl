---
title: "os — Miscellaneous operating system interfaces: Files and Directories (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-19.md
  - by-subject/python/3/python-3-library-os-21.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 1).

## Files and Directories (cont. 1)

You can check whether or not follow_symlinks is supported for a particular function on your platform using os.supports_follow_symlinks. If it’s unavailable, using it will raise a [NotImplementedError](https://docs.python.org/3/builtins/exceptions.html#NotImplementedError).     os.access(path, mode, *, dir_fd=None, effective_ids=False, follow_symlinks=True)

Use the real uid/gid to test for access to path. Note that most operations will use the effective uid/gid, therefore this routine can be used in a suid/sgid environment to test if the invoking user has the specified access to path. mode should be F_OK to test the existence of path, or it can be the inclusive OR of one or more of R_OK, W_OK, and X_OK to test permissions. Return [True](https://docs.python.org/3/builtins/constants.html#True) if access is allowed, [False](https://docs.python.org/3/builtins/constants.html#False) if not. See the Unix man page [access(2)](https://manpages.debian.org/access(2)) for more information.

This function can support specifying paths relative to directory descriptors and not following symlinks.

If effective_ids is True, access() will perform its access checks using the effective uid/gid instead of the real uid/gid. effective_ids may not be supported on your platform; you can check whether or not it is available using os.supports_effective_ids. If it is unavailable, using it will raise a [NotImplementedError](https://docs.python.org/3/builtins/exceptions.html#NotImplementedError).

Note

Using access() to check if a user is authorized to e.g. open a file before actually doing so using [open()](https://docs.python.org/3/builtins/functions.html#open) creates a security hole, because the user might exploit the short time interval between checking and opening the file to manipulate it. It’s preferable to use [EAFP](https://docs.python.org/3/glossary.html#term-EAFP) techniques. For example:

## Files and Directories (cont. 2)

```
if os.access("myfile", os.R_OK):
    with open("myfile") as fp:
        return fp.read()
return "some default data"

```

is better written as:

```
try:
    fp = open("myfile")
except PermissionError:
    return "some default data"
else:
    with fp:
        return fp.read()

```

Note

I/O operations may fail even when access() indicates that they would succeed, particularly for operations on network filesystems which may have permissions semantics beyond the usual POSIX permission-bit model.

Changed in version 3.3: Added the dir_fd, effective_ids, and follow_symlinks parameters.

Changed in version 3.6: Accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object).     os.F_OK  os.R_OK  os.W_OK  os.X_OK

Values to pass as the mode parameter of access() to test the existence, readability, writability and executability of path, respectively.    os.chdir(path)

Change the current working directory to path.

This function can support specifying a file descriptor. The descriptor must refer to an opened directory, not an open file.

This function can raise [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) and subclasses such as [FileNotFoundError](https://docs.python.org/3/builtins/exceptions.html#FileNotFoundError), [PermissionError](https://docs.python.org/3/builtins/exceptions.html#PermissionError), and [NotADirectoryError](https://docs.python.org/3/builtins/exceptions.html#NotADirectoryError).

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.chdir with argument path.

See also

The [contextlib.chdir()](by-subject/python/3/python-3-library-contextlib.md) context manager, which changes the current working directory on entering and restores the previous one on exit.

Changed in version 3.3: Added support for specifying path as a file descriptor on some platforms.

Changed in version 3.6: Accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object).     os.chflags(path, flags, *, follow_symlinks=True)
