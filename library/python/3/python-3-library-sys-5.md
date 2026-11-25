---
title: "sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 8)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sys.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 8)."
relates_to:
  - by-subject/python/3/python-3-library-sys.md
  - by-subject/python/3/python-3-library-sys-4.md
  - by-subject/python/3/python-3-library-sys-6.md
---

# sys — System-specific parameters and functions

> Source: https://docs.python.org/3/library/sys.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 8).

## sys — System-specific parameters and functions (continued 8)

Emscripten version as tuple of ints (major, minor, micro), e.g. (3, 1, 8).    _emscripten_info.runtime

Runtime string, e.g. browser user agent, 'Node.js v14.18.2', or 'UNKNOWN'.    _emscripten_info.pthreads

True if Python is compiled with Emscripten pthreads support.    _emscripten_info.shared_memory

True if Python is compiled with shared memory support.

[Availability](https://docs.python.org/3/library/intro.html#availability): Emscripten.

Added in version 3.11.     sys.pycache_prefix

If this is set (not None), Python will write bytecode-cache .pyc files to (and read them from) a parallel directory tree rooted at this directory, rather than from __pycache__ directories in the source code tree. Any __pycache__ directories in the source code tree will be ignored and new .pyc files written within the pycache prefix. Thus if you use [compileall](https://docs.python.org/3/library/compileall.html#module-compileall) as a pre-build step, you must ensure you run it with the same pycache prefix (if any) that you will use at runtime.

A relative path is interpreted relative to the current working directory.

This value is initially set based on the value of the [-X](by-subject/python/3/python-3-using-cmdline.md) pycache_prefix=PATH command-line option or the [PYTHONPYCACHEPREFIX](by-subject/python/3/python-3-using-cmdline.md) environment variable (command-line takes precedence). If neither are set, it is None.

Added in version 3.8.     sys.excepthook(type, value, traceback)

This function prints out a given traceback and exception to sys.stderr.

When an exception other than [SystemExit](https://docs.python.org/3/builtins/exceptions.html#SystemExit) is raised and uncaught, the interpreter calls sys.excepthook with three arguments, the exception class, exception instance, and a traceback object. In an interactive session this happens just before control is returned to the prompt; in a Python program this happens just before the program exits. The handling of such top-level exceptions can be customized by assigning another three-argument function to sys.excepthook.

## sys — System-specific parameters and functions (continued 9)

Raise an auditing event sys.excepthook with arguments hook, type, value, traceback when an uncaught exception occurs. If no hook has been set, hook may be None. If any hook raises an exception derived from [RuntimeError](https://docs.python.org/3/builtins/exceptions.html#RuntimeError) the call to the hook will be suppressed. Otherwise, the audit hook exception will be reported as unraisable and sys.excepthook will be called.

See also

The sys.unraisablehook() function handles unraisable exceptions and the [threading.excepthook()](https://docs.python.org/3/library/threading.html#threading.excepthook) function handles exception raised by [threading.Thread.run()](https://docs.python.org/3/library/threading.html#threading.Thread.run).     sys.__breakpointhook__  sys.__displayhook__  sys.__excepthook__  sys.__unraisablehook__

These objects contain the original values of breakpointhook, displayhook, excepthook, and unraisablehook at the start of the program. They are saved so that breakpointhook, displayhook and excepthook, unraisablehook can be restored in case they happen to get replaced with broken or alternative objects.

Added in version 3.7: __breakpointhook__

Added in version 3.8: __unraisablehook__     sys.exception()

This function, when called while an exception handler is executing (such as an except or except* clause), returns the exception instance that was caught by this handler. When exception handlers are nested within one another, only the exception handled by the innermost handler is accessible.

If no exception handler is executing, this function returns None.

Added in version 3.11.     sys.exc_info()
