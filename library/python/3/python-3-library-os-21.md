---
title: "os — Miscellaneous operating system interfaces: Files and Directories (cont. 3)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 3)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-20.md
  - by-subject/python/3/python-3-library-os-22.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 3).

## Files and Directories (cont. 3)

Set the flags of path to the numeric flags. flags may take a combination (bitwise OR) of the following values (as defined in the [stat](https://docs.python.org/3/library/stat.html#module-stat) module):
- [stat.UF_NODUMP](https://docs.python.org/3/library/stat.html#stat.UF_NODUMP)
- [stat.UF_IMMUTABLE](https://docs.python.org/3/library/stat.html#stat.UF_IMMUTABLE)
- [stat.UF_APPEND](https://docs.python.org/3/library/stat.html#stat.UF_APPEND)
- [stat.UF_OPAQUE](https://docs.python.org/3/library/stat.html#stat.UF_OPAQUE)
- [stat.UF_NOUNLINK](https://docs.python.org/3/library/stat.html#stat.UF_NOUNLINK)
- [stat.UF_COMPRESSED](https://docs.python.org/3/library/stat.html#stat.UF_COMPRESSED)
- [stat.UF_HIDDEN](https://docs.python.org/3/library/stat.html#stat.UF_HIDDEN)
- [stat.SF_ARCHIVED](https://docs.python.org/3/library/stat.html#stat.SF_ARCHIVED)
- [stat.SF_IMMUTABLE](https://docs.python.org/3/library/stat.html#stat.SF_IMMUTABLE)
- [stat.SF_APPEND](https://docs.python.org/3/library/stat.html#stat.SF_APPEND)
- [stat.SF_NOUNLINK](https://docs.python.org/3/library/stat.html#stat.SF_NOUNLINK)
- [stat.SF_SNAPSHOT](https://docs.python.org/3/library/stat.html#stat.SF_SNAPSHOT)

This function can support not following symlinks.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.chflags with arguments path, flags.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.

Changed in version 3.3: Added the follow_symlinks parameter.

Changed in version 3.6: Accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object).     os.chmod(path, mode, *, dir_fd=None, follow_symlinks=True)

## Files and Directories (cont. 4)

Change the mode of path to the numeric mode. mode may take one of the following values (as defined in the [stat](https://docs.python.org/3/library/stat.html#module-stat) module) or bitwise ORed combinations of them:
- [stat.S_ISUID](https://docs.python.org/3/library/stat.html#stat.S_ISUID)
- [stat.S_ISGID](https://docs.python.org/3/library/stat.html#stat.S_ISGID)
- [stat.S_ENFMT](https://docs.python.org/3/library/stat.html#stat.S_ENFMT)
- [stat.S_ISVTX](https://docs.python.org/3/library/stat.html#stat.S_ISVTX)
- [stat.S_IREAD](https://docs.python.org/3/library/stat.html#stat.S_IREAD)
- [stat.S_IWRITE](https://docs.python.org/3/library/stat.html#stat.S_IWRITE)
- [stat.S_IEXEC](https://docs.python.org/3/library/stat.html#stat.S_IEXEC)
- [stat.S_IRWXU](https://docs.python.org/3/library/stat.html#stat.S_IRWXU)
- [stat.S_IRUSR](https://docs.python.org/3/library/stat.html#stat.S_IRUSR)
- [stat.S_IWUSR](https://docs.python.org/3/library/stat.html#stat.S_IWUSR)
- [stat.S_IXUSR](https://docs.python.org/3/library/stat.html#stat.S_IXUSR)
- [stat.S_IRWXG](https://docs.python.org/3/library/stat.html#stat.S_IRWXG)
- [stat.S_IRGRP](https://docs.python.org/3/library/stat.html#stat.S_IRGRP)
- [stat.S_IWGRP](https://docs.python.org/3/library/stat.html#stat.S_IWGRP)
- [stat.S_IXGRP](https://docs.python.org/3/library/stat.html#stat.S_IXGRP)
- [stat.S_IRWXO](https://docs.python.org/3/library/stat.html#stat.S_IRWXO)
- [stat.S_IROTH](https://docs.python.org/3/library/stat.html#stat.S_IROTH)
- [stat.S_IWOTH](https://docs.python.org/3/library/stat.html#stat.S_IWOTH)
- [stat.S_IXOTH](https://docs.python.org/3/library/stat.html#stat.S_IXOTH)

This function can support specifying a file descriptor, paths relative to directory descriptors and not following symlinks.

Note

Although Windows supports chmod(), you can only set the file’s read-only flag with it (via the stat.S_IWRITE and stat.S_IREAD constants or a corresponding integer value). All other bits are ignored. The default value of follow_symlinks is False on Windows.

The function is limited on WASI, see [WebAssembly platforms](https://docs.python.org/3/library/intro.html#wasm-availability) for more information.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.chmod with arguments path, mode, dir_fd.

Changed in version 3.3: Added support for specifying path as an open file descriptor, and the dir_fd and follow_symlinks arguments.

Changed in version 3.6: Accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object).
