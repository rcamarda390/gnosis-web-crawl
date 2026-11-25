---
title: "os — Miscellaneous operating system interfaces: Files and Directories (cont. 5)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 5)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-21.md
  - by-subject/python/3/python-3-library-os-23.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 5).

## Files and Directories (cont. 5)

Changed in version 3.13: Added support for a file descriptor and the follow_symlinks argument on Windows.     os.chown(path, uid, gid, *, dir_fd=None, follow_symlinks=True)

Change the owner and group id of path to the numeric uid and gid. To leave one of the ids unchanged, set it to -1.

This function can support specifying a file descriptor, paths relative to directory descriptors and not following symlinks.

See [shutil.chown()](by-subject/python/3/python-3-library-shutil.md) for a higher-level function that accepts names in addition to numeric ids.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.chown with arguments path, uid, gid, dir_fd.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix.

The function is limited on WASI, see [WebAssembly platforms](https://docs.python.org/3/library/intro.html#wasm-availability) for more information.

Changed in version 3.3: Added support for specifying path as an open file descriptor, and the dir_fd and follow_symlinks arguments.

Changed in version 3.6: Supports a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object).     os.chroot(path)

Change the root directory of the current process to path.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI, not Android.

Changed in version 3.6: Accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object).     os.fchdir(fd)

Change the current working directory to the directory represented by the file descriptor fd. The descriptor must refer to an opened directory, not an open file. As of Python 3.3, this is equivalent to os.chdir(fd).

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.chdir with argument path.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix.     os.getcwd()

Return a string representing the current working directory.    os.getcwdb()

Return a bytestring representing the current working directory.

## Files and Directories (cont. 6)

Changed in version 3.8: The function now uses the UTF-8 encoding on Windows, rather than the ANSI code page: see [PEP 529](https://peps.python.org/pep-0529/) for the rationale. The function is no longer deprecated on Windows.     os.lchflags(path, flags)

Set the flags of path to the numeric flags, like chflags(), but do not follow symbolic links. As of Python 3.3, this is equivalent to os.chflags(path, flags, follow_symlinks=False).

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.chflags with arguments path, flags.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.

Changed in version 3.6: Accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object).     os.lchmod(path, mode)

Change the mode of path to the numeric mode. If path is a symlink, this affects the symlink rather than the target. See the docs for chmod() for possible values of mode. As of Python 3.3, this is equivalent to os.chmod(path, mode, follow_symlinks=False).

lchmod() is not part of POSIX, but Unix implementations may have it if changing the mode of symbolic links is supported.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.chmod with arguments path, mode, dir_fd.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, Windows, not Linux, FreeBSD >= 1.3, NetBSD >= 1.3, not OpenBSD

Changed in version 3.6: Accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object).

Changed in version 3.13: Added support on Windows.     os.lchown(path, uid, gid)

Change the owner and group id of path to the numeric uid and gid. This function will not follow symbolic links. As of Python 3.3, this is equivalent to os.chown(path, uid, gid, follow_symlinks=False).

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.chown with arguments path, uid, gid, dir_fd.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix.
