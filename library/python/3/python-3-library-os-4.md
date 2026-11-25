---
title: "os — Miscellaneous operating system interfaces: Process Parameters (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Process Parameters (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-3.md
  - by-subject/python/3/python-3-library-os-5.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Process Parameters (cont. 1).

## Process Parameters (cont. 1)

If the [clearenv(3)](https://manpages.debian.org/clearenv(3)) function is available, the [clear()](https://docs.python.org/3/builtins/stdtypes.html#dict.clear) method uses it and emits a single os._clearenv audit event. Otherwise, it emits an os.unsetenv event on each deleted variable.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.unsetenv with argument key.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os._clearenv with no arguments.

See also

The os.reload_environ() function.

Changed in version 3.9: Updated to support [PEP 584](https://peps.python.org/pep-0584/)’s merge (|) and update (|=) operators.

Changed in version 3.15: The [clear()](https://docs.python.org/3/builtins/stdtypes.html#dict.clear) method can now emit an os._clearenv audit event.     os.environb

Bytes version of environ: a [mapping](https://docs.python.org/3/glossary.html#term-mapping) object where both keys and values are [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes) objects representing the process environment. environ and environb are synchronized (modifying environb updates environ, and vice versa).

environb is only available if supports_bytes_environ is True.

Added in version 3.2.

Changed in version 3.9: Updated to support [PEP 584](https://peps.python.org/pep-0584/)’s merge (|) and update (|=) operators.     os.reload_environ()

The os.environ and os.environb mappings are a cache of environment variables at the time that Python started. As such, changes to the current process environment are not reflected if made outside Python, or by os.putenv() or os.unsetenv(). Use os.reload_environ() to update os.environ and os.environb with any such changes to the current process environment.

Warning

## Process Parameters (cont. 2)

This function is not thread-safe. Calling it while the environment is being modified in another thread is an undefined behavior. Reading from os.environ or os.environb, or calling os.getenv() while reloading, may return an empty result.

Added in version 3.14.     os.chdir(path)  os.fchdir(fd)  os.getcwd()

These functions are described in Files and Directories.    os.fsencode(filename)

Encode [path-like](https://docs.python.org/3/glossary.html#term-path-like-object) filename to the [filesystem encoding and error handler](https://docs.python.org/3/glossary.html#term-filesystem-encoding-and-error-handler); return [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes) unchanged.

fsdecode() is the reverse function.

Added in version 3.2.

Changed in version 3.6: Support added to accept objects implementing the os.PathLike interface.     os.fsdecode(filename)

Decode the [path-like](https://docs.python.org/3/glossary.html#term-path-like-object) filename from the [filesystem encoding and error handler](https://docs.python.org/3/glossary.html#term-filesystem-encoding-and-error-handler); return [str](https://docs.python.org/3/builtins/stdtypes.html#str) unchanged.

fsencode() is the reverse function.

Added in version 3.2.

Changed in version 3.6: Support added to accept objects implementing the os.PathLike interface.     os.fspath(path)

Return the file system representation of the path.

If [str](https://docs.python.org/3/builtins/stdtypes.html#str) or [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes) is passed in, it is returned unchanged. Otherwise __fspath__() is called and its value is returned as long as it is a str or bytes object. In all other cases, [TypeError](https://docs.python.org/3/builtins/exceptions.html#TypeError) is raised.

Added in version 3.6.     class os.PathLike

An [abstract base class](https://docs.python.org/3/glossary.html#term-abstract-base-class) for objects representing a file system path, e.g. [pathlib.PurePath](by-subject/python/3/python-3-library-pathlib.md).
