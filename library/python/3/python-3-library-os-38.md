---
title: "os — Miscellaneous operating system interfaces: Files and Directories (cont. 37)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 37)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-37.md
  - by-subject/python/3/python-3-library-os-39.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 37).

## Files and Directories (cont. 37)

A [set](https://docs.python.org/3/builtins/stdtypes.html#set) object indicating which functions in the os module permit specifying their path parameter as an open file descriptor on the local platform. Different platforms provide different features, and the underlying functionality Python uses to accept open file descriptors as path arguments is not available on all platforms Python supports.

To determine whether a particular function permits specifying an open file descriptor for its path parameter, use the in operator on supports_fd. As an example, this expression evaluates to True if os.chdir() accepts open file descriptors for path on your local platform:

```
os.chdir in os.supports_fd

```

Added in version 3.3.     os.supports_follow_symlinks

A [set](https://docs.python.org/3/builtins/stdtypes.html#set) object indicating which functions in the os module accept False for their follow_symlinks parameter on the local platform. Different platforms provide different features, and the underlying functionality Python uses to implement follow_symlinks is not available on all platforms Python supports. For consistency’s sake, functions that may support follow_symlinks always allow specifying the parameter, but will throw an exception if the functionality is used when it’s not locally available. (Specifying True for follow_symlinks is always supported on all platforms.)

To check whether a particular function accepts False for its follow_symlinks parameter, use the in operator on supports_follow_symlinks. As an example, this expression evaluates to True if you may specify follow_symlinks=False when calling os.stat() on the local platform:

```
os.stat in os.supports_follow_symlinks

```

Added in version 3.3.     os.symlink(src, dst, target_is_directory=False, *, dir_fd=None)

Create a symbolic link pointing to src named dst.

The src parameter refers to the target of the link (the file or directory being linked to), and dst is the name of the link being created.

## Files and Directories (cont. 38)

On Windows, a symlink represents either a file or a directory, and does not morph to the target dynamically. If the target is present, the type of the symlink will be created to match. Otherwise, the symlink will be created as a directory if target_is_directory is True or a file symlink (the default) otherwise. On non-Windows platforms, target_is_directory is ignored.

This function can support paths relative to directory descriptors.

Note

On newer versions of Windows 10, unprivileged accounts can create symlinks if Developer Mode is enabled. When Developer Mode is not available/enabled, the SeCreateSymbolicLinkPrivilege privilege is required, or the process must be run as an administrator.

[OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) is raised when the function is called by an unprivileged user.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.symlink with arguments src, dst, dir_fd.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, Windows.

The function is limited on WASI, see [WebAssembly platforms](https://docs.python.org/3/library/intro.html#wasm-availability) for more information.

Changed in version 3.2: Added support for Windows 6.0 (Vista) symbolic links.

Changed in version 3.3: Added the dir_fd parameter, and now allow target_is_directory on non-Windows platforms.

Changed in version 3.6: Accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object) for src and dst.

Changed in version 3.8: Added support for unelevated symlinks on Windows with Developer Mode.     os.sync()

Force write of everything to disk.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix.

Added in version 3.3.     os.truncate(path, length)

Truncate the file corresponding to path, so that it is at most length bytes in size.

This function can support specifying a file descriptor.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.truncate with arguments path, length.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, Windows.

Added in version 3.3.
