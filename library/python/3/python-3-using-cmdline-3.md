---
title: "1. Command line and environment: 1.1.1. Interface options (cont. 3)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/using/cmdline.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use 1. Command line and environment: 1.1.1. Interface options (cont. 3)."
relates_to:
  - by-subject/python/3/python-3-using-cmdline.md
  - by-subject/python/3/python-3-using-cmdline-2.md
  - by-subject/python/3/python-3-using-cmdline-4.md
---

# 1. Command line and environment

> Source: https://docs.python.org/3/using/cmdline.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 1. Command line and environment: 1.1.1. Interface options (cont. 3).

## 1.1.1. Interface options (cont. 3)

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) cpython.run_file with argument filename.

See also  [runpy.run_path()](https://docs.python.org/3/library/runpy.html#runpy.run_path)

Equivalent functionality directly available to Python code

If no interface option is given, -i is implied, sys.argv[0] is an empty string ("") and the current directory will be added to the start of [sys.path](by-subject/python/3/python-3-library-sys.md). Also, tab-completion and history editing is automatically enabled, if available on your platform (see [Readline configuration](https://docs.python.org/3/library/site.html#rlcompleter-config)).

See also

[Invoking the Interpreter](https://docs.python.org/3/tutorial/interpreter.html#tut-invoking)

Changed in version 3.4: Automatic enabling of tab-completion and history editing.

## 1.1.2. Generic options   -?  -h  --help

Print a short description of all command line options and corresponding environment variables and exit.    --help-env

Print a short description of Python-specific environment variables and exit.

Added in version 3.11.     --help-xoptions

Print a description of implementation-specific -X options and exit.

Added in version 3.11.     --help-all

Print complete usage information and exit.

Added in version 3.11.     -V  --version

Print the Python version number and exit. Example output could be:

```
Python 3.8.0b2+

```

When given twice, print more information about the build, like:

```
Python 3.8.0b2+ (3.8:0c076caaa8, Apr 20 2019, 21:55:00)
[GCC 6.2.0 20161005]

```

Added in version 3.6: The -VV option.

## 1.1.3. Miscellaneous options   -b

Issue a warning when converting [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes) or [bytearray](https://docs.python.org/3/builtins/stdtypes.html#bytearray) to [str](https://docs.python.org/3/builtins/stdtypes.html#str) without specifying encoding or comparing bytes or bytearray with str or bytes with [int](https://docs.python.org/3/builtins/functions.html#int). Issue an error when the option is given twice (-bb).

Changed in version 3.5: Affects also comparisons of [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes) with [int](https://docs.python.org/3/builtins/functions.html#int).

Deprecated since version 3.15: Deprecate -b and -bb command line options and schedule them to become no-op in Python 3.17. These were primarily helpers for the Python 2 -> 3 transition. Starting with Python 3.17, no [BytesWarning](https://docs.python.org/3/builtins/exceptions.html#BytesWarning) will be raised for these cases; use a type checker instead.     -B

If given, Python won’t try to write .pyc files on the import of source modules. See also PYTHONDONTWRITEBYTECODE.    --check-hash-based-pycs default|always|never

Control the validation behavior of hash-based .pyc files. See [Cached bytecode invalidation](https://docs.python.org/3/reference/import.html#pyc-invalidation). When set to default, checked and unchecked hash-based bytecode cache files are validated according to their default semantics. When set to always, all hash-based .pyc files, whether checked or unchecked, are validated against their corresponding source file. When set to never, hash-based .pyc files are not validated against their corresponding source files.

The semantics of timestamp-based .pyc files are unaffected by this option.    -d

Turn on parser debugging output (for expert only). See also the PYTHONDEBUG environment variable.

This option requires a [debug build of Python](https://docs.python.org/3/using/configure.html#debug-build), otherwise it’s ignored.    -E

Ignore all PYTHON* environment variables, e.g. PYTHONPATH and PYTHONHOME, that might be set.
