---
title: "sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 27)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sys.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 27)."
relates_to:
  - by-subject/python/3/python-3-library-sys.md
  - by-subject/python/3/python-3-library-sys-13.md
  - by-subject/python/3/python-3-library-sys-15.md
---

# sys — System-specific parameters and functions

> Source: https://docs.python.org/3/library/sys.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 27).

## sys — System-specific parameters and functions (continued 27)

The default value for sys.get_int_max_str_digits() when it is not otherwise explicitly configured.    int_info.str_digits_check_threshold

The minimum non-zero value for sys.set_int_max_str_digits(), [PYTHONINTMAXSTRDIGITS](by-subject/python/3/python-3-using-cmdline.md), or [-X int_max_str_digits](by-subject/python/3/python-3-using-cmdline.md).

Added in version 3.1.

Changed in version 3.11: Added default_max_str_digits and str_digits_check_threshold.     sys.__interactivehook__

When this attribute exists, its value is automatically called (with no arguments) when the interpreter is launched in [interactive mode](https://docs.python.org/3/tutorial/interpreter.html#tut-interactive). This is done after the [PYTHONSTARTUP](by-subject/python/3/python-3-using-cmdline.md) file is read, so that you can set this hook there. The [site](https://docs.python.org/3/library/site.html#module-site) module [sets this](https://docs.python.org/3/library/site.html#rlcompleter-config).

Raises an auditing event cpython.run_interactivehook with the hook object as the argument when the hook is called on startup.

Added in version 3.4.     sys.intern(string)

Enter string in the table of “interned” strings and return the interned string – which is string itself or a copy. Interning strings is useful to gain a little performance on dictionary lookup – if the keys in a dictionary are interned, and the lookup key is interned, the key comparisons (after hashing) can be done by a pointer compare instead of a string compare. Normally, the names used in Python programs are automatically interned, and the dictionaries used to hold module, class or instance attributes have interned keys.

Interned strings are not [immortal](https://docs.python.org/3/glossary.html#term-immortal); you must keep a reference to the return value of intern() around to benefit from it.    sys._is_gil_enabled()

## sys — System-specific parameters and functions (continued 28)

Return [True](https://docs.python.org/3/builtins/constants.html#True) if the [GIL](https://docs.python.org/3/glossary.html#term-GIL) is enabled and [False](https://docs.python.org/3/builtins/constants.html#False) if it is disabled.

Added in version 3.13.

CPython implementation detail: It is not guaranteed to exist in all implementations of Python.     sys.is_finalizing()

Return [True](https://docs.python.org/3/builtins/constants.html#True) if the main Python interpreter is [shutting down](https://docs.python.org/3/glossary.html#term-interpreter-shutdown). Return [False](https://docs.python.org/3/builtins/constants.html#False) otherwise.

See also the [PythonFinalizationError](https://docs.python.org/3/builtins/exceptions.html#PythonFinalizationError) exception.

Added in version 3.5.     sys._jit

Utilities for observing just-in-time compilation.

CPython implementation detail: JIT compilation is an experimental implementation detail of CPython. sys._jit is not guaranteed to exist or behave the same way in all Python implementations, versions, or build configurations.

Added in version 3.14.    _jit.is_available()

Return True if the current Python executable supports JIT compilation, and False otherwise. This can be controlled by building CPython with the --experimental-jit option on Windows, and the [--enable-experimental-jit](https://docs.python.org/3/using/configure.html#cmdoption-enable-experimental-jit) option on all other platforms.    _jit.is_enabled()

Return True if JIT compilation is enabled for the current Python process (implies sys._jit.is_available()), and False otherwise. If JIT compilation is available, this can be controlled by setting the [PYTHON_JIT](by-subject/python/3/python-3-using-cmdline.md) environment variable to 0 (disabled) or 1 (enabled) at interpreter startup.    _jit.is_active()

Return True if the topmost Python frame is currently executing JIT code (implies sys._jit.is_enabled()), and False otherwise.

Note

This function is intended for testing and debugging the JIT itself. It should be avoided for any other purpose.

Note
