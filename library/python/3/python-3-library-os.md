---
title: "os — Miscellaneous operating system interfaces"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces."
relates_to:
  - by-subject/python/3/python-3-library-os-2.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces.

Source code: [Lib/os.py](https://github.com/python/cpython/tree/3.15/Lib/os.py)

This module provides a portable way of using operating system dependent functionality. If you just want to read or write a file see [open()](https://docs.python.org/3/builtins/functions.html#open), if you want to manipulate paths, see the [os.path](https://docs.python.org/3/library/os.path.html#module-os.path) module, and if you want to read all the lines in all the files on the command line see the [fileinput](https://docs.python.org/3/library/fileinput.html#module-fileinput) module. For creating temporary files and directories see the [tempfile](by-subject/python/3/python-3-library-tempfile.md) module, and for high-level file and directory handling see the [shutil](by-subject/python/3/python-3-library-shutil.md) module.

Notes on the availability of these functions:
- The design of all built-in operating system dependent modules of Python is such that as long as the same functionality is available, it uses the same interface; for example, the function os.stat(path) returns stat information about path in the same format (which happens to have originated with the POSIX interface).
- Extensions peculiar to a particular operating system are also available through the os module, but using them is of course a threat to portability.
- All functions accepting path or file names accept both bytes and string objects, and result in an object of the same type, if a path or file name is returned.
- On VxWorks, os.popen, os.fork, os.execv and os.spawn*p* are not supported.
- On WebAssembly platforms, Android and iOS, large parts of the os module are not available or behave differently. APIs related to processes (e.g. fork(), execve()) and resources (e.g. nice()) are not available. Others like getuid() and getpid() are emulated or stubs. WebAssembly platforms also lack support for signals (e.g. kill(), wait()).

Note

## os — Miscellaneous operating system interfaces (continued 1)

All functions in this module raise [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) (or subclasses thereof) in the case of invalid or inaccessible file names and paths, or other arguments that have the correct type, but are not accepted by the operating system.    exception os.error

An alias for the built-in [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) exception.    os.name

The name of the operating system dependent module imported. The following names have currently been registered: 'posix', 'nt', 'java'.

See also

[sys.platform](by-subject/python/3/python-3-library-sys.md) has a finer granularity. os.uname() gives system-dependent version information.

The [platform](https://docs.python.org/3/library/platform.html#module-platform) module provides detailed checks for the system’s identity.
