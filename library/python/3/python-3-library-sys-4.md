---
title: "sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 6)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sys.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 6)."
relates_to:
  - by-subject/python/3/python-3-library-sys.md
  - by-subject/python/3/python-3-library-sys-3.md
  - by-subject/python/3/python-3-library-sys-5.md
---

# sys — System-specific parameters and functions

> Source: https://docs.python.org/3/library/sys.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 6).

## sys — System-specific parameters and functions (continued 6)

The default implementation first consults the environment variable [PYTHONBREAKPOINT](by-subject/python/3/python-3-using-cmdline.md). If that is set to "0" then this function returns immediately; i.e. it is a no-op. If the environment variable is not set, or is set to the empty string, pdb.set_trace() is called. Otherwise this variable should name a function to run, using Python’s dotted-import nomenclature, e.g. package.subpackage.module.function. In this case, package.subpackage.module would be imported and the resulting module must have a callable named function(). This is run, passing in *args and **kws, and whatever function() returns, sys.breakpointhook() returns to the built-in [breakpoint()](https://docs.python.org/3/builtins/functions.html#breakpoint) function.

Note that if anything goes wrong while importing the callable named by [PYTHONBREAKPOINT](by-subject/python/3/python-3-using-cmdline.md), a [RuntimeWarning](https://docs.python.org/3/builtins/exceptions.html#RuntimeWarning) is reported and the breakpoint is ignored.

Also note that if sys.breakpointhook() is overridden programmatically, [PYTHONBREAKPOINT](by-subject/python/3/python-3-using-cmdline.md) is not consulted.

Added in version 3.7.     sys._debugmallocstats()

Print low-level information to stderr about the state of CPython’s memory allocator.

If Python is [built in debug mode](https://docs.python.org/3/using/configure.html#debug-build) ([configure --with-pydebug option](https://docs.python.org/3/using/configure.html#cmdoption-with-pydebug)), it also performs some expensive internal consistency checks.

Added in version 3.3.

CPython implementation detail: This function is specific to CPython. The exact output format is not defined here, and may change.     sys.dllhandle

Integer specifying the handle of the Python DLL.

[Availability](https://docs.python.org/3/library/intro.html#availability): Windows.     sys.displayhook(value)

## sys — System-specific parameters and functions (continued 7)

If value is not None, this function prints repr(value) to sys.stdout, and saves value in builtins._. If repr(value) is not encodable to sys.stdout.encoding with sys.stdout.errors error handler (which is probably 'strict'), encode it to sys.stdout.encoding with 'backslashreplace' error handler.

sys.displayhook is called on the result of evaluating an [expression](https://docs.python.org/3/glossary.html#term-expression) entered in an interactive Python session. The display of these values can be customized by assigning another one-argument function to sys.displayhook.

Pseudo-code:

```
def displayhook(value):
    if value is None:
        return
    # Set '_' to None to avoid recursion
    builtins._ = None
    text = repr(value)
    try:
        sys.stdout.write(text)
    except UnicodeEncodeError:
        bytes = text.encode(sys.stdout.encoding, 'backslashreplace')
        if hasattr(sys.stdout, 'buffer'):
            sys.stdout.buffer.write(bytes)
        else:
            text = bytes.decode(sys.stdout.encoding, 'strict')
            sys.stdout.write(text)
    sys.stdout.write("\n")
    builtins._ = value

```

Changed in version 3.2: Use 'backslashreplace' error handler on [UnicodeEncodeError](https://docs.python.org/3/builtins/exceptions.html#UnicodeEncodeError).     sys.dont_write_bytecode

If this is true, Python won’t try to write .pyc files on the import of source modules. This value is initially set to True or False depending on the [-B](by-subject/python/3/python-3-using-cmdline.md) command line option and the [PYTHONDONTWRITEBYTECODE](by-subject/python/3/python-3-using-cmdline.md) environment variable, but you can set it yourself to control bytecode file generation.    sys._emscripten_info

A [named tuple](https://docs.python.org/3/glossary.html#term-named-tuple) holding information about the environment on the wasm32-emscripten platform. The named tuple is provisional and may change in the future.   _emscripten_info.emscripten_version
