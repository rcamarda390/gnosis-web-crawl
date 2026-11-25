---
title: "os — Miscellaneous operating system interfaces: File Descriptor Operations (cont. 2)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: File Descriptor Operations (cont. 2)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-10.md
  - by-subject/python/3/python-3-library-os-12.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: File Descriptor Operations (cont. 2).

## File Descriptor Operations (cont. 2)

Changed in version 3.4: The new file descriptor is now non-inheritable.     os.dup2(fd, fd2, inheritable=True)

Duplicate file descriptor fd to fd2, closing the latter first if necessary. Return fd2. The new file descriptor is inheritable by default or non-inheritable if inheritable is False.

[Availability](https://docs.python.org/3/library/intro.html#availability): not WASI.

Changed in version 3.4: Add the optional inheritable parameter.

Changed in version 3.7: Return fd2 on success. Previously, None was always returned.     os.fchmod(fd, mode)

Change the mode of the file given by fd to the numeric mode. See the docs for chmod() for possible values of mode. As of Python 3.3, this is equivalent to os.chmod(fd, mode).

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.chmod with arguments path, mode, dir_fd.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, Windows.

The function is limited on WASI, see [WebAssembly platforms](https://docs.python.org/3/library/intro.html#wasm-availability) for more information.

Changed in version 3.13: Added support on Windows.     os.fchown(fd, uid, gid)

Change the owner and group id of the file given by fd to the numeric uid and gid. To leave one of the ids unchanged, set it to -1. See chown(). As of Python 3.3, this is equivalent to os.chown(fd, uid, gid).

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.chown with arguments path, uid, gid, dir_fd.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix.

The function is limited on WASI, see [WebAssembly platforms](https://docs.python.org/3/library/intro.html#wasm-availability) for more information.     os.fdatasync(fd)

Force write of file with filedescriptor fd to disk. Does not force update of metadata.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not macOS, not iOS.     os.fpathconf(fd, name, /)

## File Descriptor Operations (cont. 3)

Return system configuration information relevant to an open file. name specifies the configuration value to retrieve; it may be a string which is the name of a defined system value; these names are specified in a number of standards (POSIX.1, Unix 95, Unix 98, and others). Some platforms define additional names as well. The names known to the host operating system are given in the pathconf_names dictionary. For configuration variables not included in that mapping, passing an integer for name is also accepted.

If name is a string and is not known, [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) is raised. If a specific value for name is not supported by the host system, even if it is included in pathconf_names, an [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) is raised with [errno.EINVAL](https://docs.python.org/3/library/errno.html#errno.EINVAL) for the error number.

As of Python 3.3, this is equivalent to os.pathconf(fd, name).

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix.     os.fstat(fd)

Get the status of the file descriptor fd. Return a stat_result object.

As of Python 3.3, this is equivalent to os.stat(fd).

See also

The stat() function.     os.fstatvfs(fd, /)

Return information about the filesystem containing the file associated with file descriptor fd in a statvfs_result, like statvfs(). As of Python 3.3, this is equivalent to os.statvfs(fd).

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix.     os.fsync(fd)

Force write of file with filedescriptor fd to disk. On Unix, this calls the native fsync() function; on Windows, the MS _commit() function.

If you’re starting with a buffered Python [file object](https://docs.python.org/3/glossary.html#term-file-object) f, first do f.flush(), and then do os.fsync(f.fileno()), to ensure that all internal buffers associated with f are written to disk.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, Windows.     os.ftruncate(fd, length, /)
