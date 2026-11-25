---
title: "shutil — High-level file operations: Directory and files operations   shutil.copyfileobj(fsrc, fdst[, length]) (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/shutil.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use shutil — High-level file operations: Directory and files operations   shutil.copyfileobj(fsrc, fdst[, length]) (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-library-shutil.md
  - by-subject/python/3/python-3-library-shutil-3.md
---

# shutil — High-level file operations

> Source: https://docs.python.org/3/library/shutil.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use shutil — High-level file operations: Directory and files operations   shutil.copyfileobj(fsrc, fdst[, length]) (cont. 1).

## Directory and files operations   shutil.copyfileobj(fsrc, fdst[, length]) (cont. 1)

Changed in version 3.3: [IOError](https://docs.python.org/3/builtins/exceptions.html#IOError) used to be raised instead of [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError). Added follow_symlinks argument. Now returns dst.

Changed in version 3.4: Raise SameFileError instead of Error. Since the former is a subclass of the latter, this change is backward compatible.

Changed in version 3.8: Platform-specific fast-copy syscalls may be used internally in order to copy the file more efficiently. See Platform-dependent efficient copy operations section.     exception shutil.SpecialFileError

This exception is raised when copyfile() or copytree() attempt to copy a named pipe.

Added in version 2.7.     exception shutil.SameFileError

This exception is raised if source and destination in copyfile() are the same file.

Added in version 3.4.     shutil.copymode(src, dst, *, follow_symlinks=True)

Copy the permission bits from src to dst. The file contents, owner, and group are unaffected. src and dst are [path-like objects](https://docs.python.org/3/glossary.html#term-path-like-object) or path names given as strings. If follow_symlinks is false, and both src and dst are symbolic links, copymode() will attempt to modify the mode of dst itself (rather than the file it points to). This functionality is not available on every platform; please see copystat() for more information. If copymode() cannot modify symbolic links on the local platform, and it is asked to do so, it will do nothing and return.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) shutil.copymode with arguments src, dst.

Changed in version 3.3: Added follow_symlinks argument.     shutil.copystat(src, dst, *, follow_symlinks=True)

## Directory and files operations   shutil.copyfileobj(fsrc, fdst[, length]) (cont. 2)

Copy the permission bits, last access time, last modification time, and flags from src to dst. On Linux, copystat() also copies the “extended attributes” where possible. The file contents, owner, and group are unaffected. src and dst are [path-like objects](https://docs.python.org/3/glossary.html#term-path-like-object) or path names given as strings.

If follow_symlinks is false, and src and dst both refer to symbolic links, copystat() will operate on the symbolic links themselves rather than the files the symbolic links refer to—reading the information from the src symbolic link, and writing the information to the dst symbolic link.

Note

Not all platforms provide the ability to examine and modify symbolic links. Python itself can tell you what functionality is locally available.
- If os.chmod in os.supports_follow_symlinks is True, copystat() can modify the permission bits of a symbolic link.
- If os.utime in os.supports_follow_symlinks is True, copystat() can modify the last access and modification times of a symbolic link.
- If os.chflags in os.supports_follow_symlinks is True, copystat() can modify the flags of a symbolic link. (os.chflags is not available on all platforms.)

On platforms where some or all of this functionality is unavailable, when asked to modify a symbolic link, copystat() will copy everything it can. copystat() never returns failure.

Please see [os.supports_follow_symlinks](by-subject/python/3/python-3-library-os.md) for more information.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) shutil.copystat with arguments src, dst.

Changed in version 3.3: Added follow_symlinks argument and support for Linux extended attributes.     shutil.copy(src, dst, *, follow_symlinks=True)
