---
title: "sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 45)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sys.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 45)."
relates_to:
  - by-subject/python/3/python-3-library-sys.md
  - by-subject/python/3/python-3-library-sys-22.md
  - by-subject/python/3/python-3-library-sys-24.md
---

# sys — System-specific parameters and functions

> Source: https://docs.python.org/3/library/sys.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 45).

## sys — System-specific parameters and functions (continued 45)

Under all platforms, you can override the character encoding by setting the [PYTHONIOENCODING](by-subject/python/3/python-3-using-cmdline.md) environment variable before starting Python or by using the new [-X](by-subject/python/3/python-3-using-cmdline.md) utf8 command line option and [PYTHONUTF8](by-subject/python/3/python-3-using-cmdline.md) environment variable. However, for the Windows console, this only applies when [PYTHONLEGACYWINDOWSSTDIO](by-subject/python/3/python-3-using-cmdline.md) is also set.
- When interactive, the stdout stream is line-buffered. Otherwise, it is block-buffered like regular text files. The stderr stream is line-buffered in both cases. You can make both streams unbuffered by passing the [-u](by-subject/python/3/python-3-using-cmdline.md) command-line option or setting the [PYTHONUNBUFFERED](by-subject/python/3/python-3-using-cmdline.md) environment variable.

Changed in version 3.9: Non-interactive stderr is now line-buffered instead of fully buffered.

Note

To write or read binary data from/to the standard streams, use the underlying binary [buffer](by-subject/python/3/python-3-library-io.md) object. For example, to write bytes to stdout, use sys.stdout.buffer.write(b'abc').

However, if you are writing a library (and do not control in which context its code will be executed), be aware that the standard streams may be replaced with file-like objects like [io.StringIO](by-subject/python/3/python-3-library-io.md) which do not support the buffer attribute.     sys.__stdin__  sys.__stdout__  sys.__stderr__

These objects contain the original values of stdin, stderr and stdout at the start of the program. They are used during finalization, and could be useful to print to the actual standard stream no matter if the sys.std* object has been redirected.

## sys — System-specific parameters and functions (continued 46)

It can also be used to restore the actual files to known working file objects in case they have been overwritten with a broken object. However, the preferred way to do this is to explicitly save the previous stream before replacing it, and restore the saved object.

Note

Under some conditions stdin, stdout and stderr as well as the original values __stdin__, __stdout__ and __stderr__ can be None. It is usually the case for Windows GUI apps that aren’t connected to a console and Python apps started with pythonw.     sys.stdlib_module_names

A frozenset of strings containing the names of standard library modules.

It is the same on all platforms. Modules which are not available on some platforms and modules disabled at Python build are also listed. All module kinds are listed: pure Python, built-in, frozen and extension modules. Test modules are excluded.

For packages, only the main package is listed: sub-packages and sub-modules are not listed. For example, the email package is listed, but the email.mime sub-package and the email.message sub-module are not listed.

See also the sys.builtin_module_names list.

Added in version 3.10.     sys.thread_info

A [named tuple](https://docs.python.org/3/glossary.html#term-named-tuple) holding information about the thread implementation.   thread_info.name

The name of the thread implementation:
- "nt": Windows threads
- "pthread": POSIX threads
- "pthread-stubs": stub POSIX threads (on WebAssembly platforms without threading support)
- "solaris": Solaris threads     thread_info.lock

The name of the lock implementation:
- "semaphore": a lock uses a semaphore (Python 3.14 and older)
- "mutex+cond": a lock uses a mutex and a condition variable (Python 3.14 and older)
- "pymutex": a lock uses the [PyMutex](https://docs.python.org/3/c-api/synchronization.html#c.PyMutex) implementation (Python 3.15 and newer)
- None if this information is unknown     thread_info.version
