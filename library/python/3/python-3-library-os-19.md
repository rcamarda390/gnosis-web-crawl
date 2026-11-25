---
title: "os — Miscellaneous operating system interfaces: Inheritance of File Descriptors"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Inheritance of File Descriptors."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-18.md
  - by-subject/python/3/python-3-library-os-20.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Inheritance of File Descriptors.

## Inheritance of File Descriptors

Added in version 3.4.

A file descriptor has an “inheritable” flag which indicates if the file descriptor can be inherited by child processes. Since Python 3.4, file descriptors created by Python are non-inheritable by default.

On UNIX, non-inheritable file descriptors are closed in child processes at the execution of a new program, other file descriptors are inherited. Note that non-inheritable file descriptors are still inherited by child processes on os.fork().

On Windows, non-inheritable handles and file descriptors are closed in child processes, except for standard streams (file descriptors 0, 1 and 2: stdin, stdout and stderr), which are always inherited. Using spawn* functions, all inheritable handles and all inheritable file descriptors are inherited. Using the [subprocess](by-subject/python/3/python-3-library-subprocess.md) module, all file descriptors except standard streams are closed, and inheritable handles are only inherited if the close_fds parameter is False.

On WebAssembly platforms, the file descriptor cannot be modified.   os.get_inheritable(fd, /)

Get the “inheritable” flag of the specified file descriptor (a boolean).    os.set_inheritable(fd, inheritable, /)

Set the “inheritable” flag of the specified file descriptor.    os.get_handle_inheritable(handle, /)

Get the “inheritable” flag of the specified handle (a boolean).

[Availability](https://docs.python.org/3/library/intro.html#availability): Windows.     os.set_handle_inheritable(handle, inheritable, /)

Set the “inheritable” flag of the specified handle.

[Availability](https://docs.python.org/3/library/intro.html#availability): Windows.

## Files and Directories

On some Unix platforms, many of these functions support one or more of these features:
- specifying a file descriptor: Normally the path argument provided to functions in the os module must be a string specifying a file path. However, some functions now alternatively accept an open file descriptor for their path argument. The function will then operate on the file referred to by the descriptor. For POSIX systems, Python will call the variant of the function prefixed with f (e.g. call fchdir instead of chdir).

You can check whether or not path can be specified as a file descriptor for a particular function on your platform using os.supports_fd. If this functionality is unavailable, using it will raise a [NotImplementedError](https://docs.python.org/3/builtins/exceptions.html#NotImplementedError).

If the function also supports dir_fd or follow_symlinks arguments, it’s an error to specify one of those when supplying path as a file descriptor.
- paths relative to directory descriptors: If dir_fd is not None, it should be a file descriptor referring to a directory, and the path to operate on should be relative; path will then be relative to that directory. If the path is absolute, dir_fd is ignored. For POSIX systems, Python will call the variant of the function with an at suffix and possibly prefixed with f (e.g. call faccessat instead of access).

You can check whether or not dir_fd is supported for a particular function on your platform using os.supports_dir_fd. If it’s unavailable, using it will raise a [NotImplementedError](https://docs.python.org/3/builtins/exceptions.html#NotImplementedError).
- not following symlinks: If follow_symlinks is False, and the last element of the path to operate on is a symbolic link, the function will operate on the symbolic link itself rather than the file pointed to by the link. For POSIX systems, Python will call the l... variant of the function.
