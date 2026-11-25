---
title: "sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 29)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sys.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 29)."
relates_to:
  - by-subject/python/3/python-3-library-sys.md
  - by-subject/python/3/python-3-library-sys-14.md
  - by-subject/python/3/python-3-library-sys-16.md
---

# sys — System-specific parameters and functions

> Source: https://docs.python.org/3/library/sys.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 29).

## sys — System-specific parameters and functions (continued 29)

Due to the nature of tracing JIT compilers, repeated calls to this function may give surprising results. For example, branching on its return value will likely lead to unexpected behavior (if doing so causes JIT code to be entered or exited):

```
>>> for warmup in range(BIG_NUMBER):
...     # This line is "hot", and is eventually JIT-compiled:
...     if sys._jit.is_active():
...         # This line is "cold", and is run in the interpreter:
...         assert sys._jit.is_active()
...
Traceback (most recent call last):
  File "<stdin>", line 5, in <module>
    assert sys._jit.is_active()
           ~~~~~~~~~~~~~~~~~~^^
AssertionError

```

       sys.last_exc

This variable is not always defined; it is set to the exception instance when an exception is not handled and the interpreter prints an error message and a stack traceback. Its intended use is to allow an interactive user to import a debugger module and engage in post-mortem debugging without having to re-execute the command that caused the error. (Typical use is import pdb; pdb.pm() to enter the post-mortem debugger; see [pdb](https://docs.python.org/3/library/pdb.html#module-pdb) module for more information.)

Added in version 3.12.     sys._is_immortal(op)

Return [True](https://docs.python.org/3/builtins/constants.html#True) if the given object is [immortal](https://docs.python.org/3/glossary.html#term-immortal), [False](https://docs.python.org/3/builtins/constants.html#False) otherwise.

Note

Objects that are immortal (and thus return True upon being passed to this function) are not guaranteed to be immortal in future versions, and vice versa for mortal objects.

Added in version 3.14.

CPython implementation detail: This function should be used for specialized purposes only. It is not guaranteed to exist in all implementations of Python.     sys._is_interned(string)

Return [True](https://docs.python.org/3/builtins/constants.html#True) if the given string is “interned”, [False](https://docs.python.org/3/builtins/constants.html#False) otherwise.

Added in version 3.13.

## sys — System-specific parameters and functions (continued 30)

CPython implementation detail: It is not guaranteed to exist in all implementations of Python.     sys.last_type  sys.last_value  sys.last_traceback

These three variables are deprecated; use sys.last_exc instead. They hold the legacy representation of sys.last_exc, as returned from exc_info() above.    sys.lazy_modules

A [set](https://docs.python.org/3/builtins/stdtypes.html#set) of fully qualified module name strings that have been lazily imported in the current interpreter but not yet loaded. When a lazily imported module is accessed for the first time, its name is typically removed from this set.

The set may contain some additional strings. It is intended for debugging and introspection, and consumers are expected to verify each entry’s status.

CPython implementation detail: Currently, lazy_modules may also contain:
- names of attributes (non-modules), such as "pathlib.Path" after running lazy from pathlib import Path, and
- names of items than have already been accessed.

In future versions of Python, these may be removed, and/or additional extras may be added.

See also set_lazy_imports() and [PEP 810](https://peps.python.org/pep-0810/).

Added in version 3.15.     sys.maxsize

An integer giving the maximum value a variable of type [Py_ssize_t](https://docs.python.org/3/c-api/intro.html#c.Py_ssize_t) can take. It’s usually 231 - 1 on a 32-bit platform and 263 - 1 on a 64-bit platform.    sys.maxunicode

An integer giving the value of the largest Unicode code point, i.e. 1114111 (0x10FFFF in hexadecimal).

Changed in version 3.3: Before [PEP 393](https://peps.python.org/pep-0393/), sys.maxunicode used to be either 0xFFFF or 0x10FFFF, depending on the configuration option that specified whether Unicode characters were stored as UCS-2 or UCS-4.     sys.meta_path
