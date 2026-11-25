---
title: "1. Command line and environment: 1.1.3. Miscellaneous options   -b (cont. 5)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/using/cmdline.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use 1. Command line and environment: 1.1.3. Miscellaneous options   -b (cont. 5)."
relates_to:
  - by-subject/python/3/python-3-using-cmdline.md
  - by-subject/python/3/python-3-using-cmdline-5.md
  - by-subject/python/3/python-3-using-cmdline-7.md
---

# 1. Command line and environment

> Source: https://docs.python.org/3/using/cmdline.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 1. Command line and environment: 1.1.3. Miscellaneous options   -b (cont. 5).

## 1.1.3. Miscellaneous options   -b (cont. 5)

Changed in version 3.15: Added regular expression support for message and module.     -x

Skip the first line of the source, allowing use of non-Unix forms of #!cmd.

This can be used to turn a Python script into a Windows batch file. Similarly to adding a shebang line and setting the executable bit on Unix, the extension of the Python script can be changed to .bat and the following line can be added at the start of the script:

```
@py -x "%~f0" %* & exit /b

```

Or, to specify the path to the Python interpreter explicitly:

```
@"C:\Path\to\python.exe" -x "%~f0" %* & exit /b

```

Unlike a shebang line which is a Python comment, this line is not valid Python syntax, and the -x option is needed to skip it.    -X

Reserved for various implementation-specific options. CPython currently defines the following possible values:
- -X faulthandler to enable [faulthandler](https://docs.python.org/3/library/faulthandler.html#module-faulthandler). See also PYTHONFAULTHANDLER.

Added in version 3.3.
- -X showrefcount to output the total reference count and number of used memory blocks when the program finishes or after each statement in the interactive interpreter. This only works on [debug builds](https://docs.python.org/3/using/configure.html#debug-build).

Added in version 3.4.
- -X tracemalloc to start tracing Python memory allocations using the [tracemalloc](https://docs.python.org/3/library/tracemalloc.html#module-tracemalloc) module. By default, only the most recent frame is stored in a traceback of a trace. Use -X tracemalloc=NFRAME to start tracing with a traceback limit of NFRAME frames. See [tracemalloc.start()](https://docs.python.org/3/library/tracemalloc.html#tracemalloc.start) and PYTHONTRACEMALLOC for more information.

Added in version 3.4.
- -X int_max_str_digits configures the [integer string conversion length limitation](https://docs.python.org/3/builtins/stdtypes.html#int-max-str-digits). See also PYTHONINTMAXSTRDIGITS.

## 1.1.3. Miscellaneous options   -b (cont. 6)

Added in version 3.11.
- -X importtime to show how long each import takes. It shows module name, cumulative time (including nested imports) and self time (excluding nested imports). Note that its output may be broken in multi-threaded application. Typical usage is python -X importtime -c 'import asyncio'.

-X importtime=2 enables additional output that indicates when an imported module has already been loaded. In such cases, the string cached will be printed in both time columns.

See also PYTHONPROFILEIMPORTTIME.

Added in version 3.7.

Changed in version 3.14: Added -X importtime=2 to also trace imports of loaded modules, and reserved values other than 1 and 2 for future use.
- -X dev: enable [Python Development Mode](https://docs.python.org/3/library/devmode.html#devmode), introducing additional runtime checks that are too expensive to be enabled by default. See also PYTHONDEVMODE.

Added in version 3.7.
- -X utf8 enables the [Python UTF-8 Mode](by-subject/python/3/python-3-library-os.md). -X utf8=0 explicitly disables [Python UTF-8 Mode](by-subject/python/3/python-3-library-os.md) (even when it would otherwise activate automatically). See also PYTHONUTF8.

Added in version 3.7.
- -X pycache_prefix=PATH enables writing .pyc files to a parallel tree rooted at the given directory instead of to the code tree. See also PYTHONPYCACHEPREFIX.

Added in version 3.8.
- -X warn_default_encoding issues a [EncodingWarning](https://docs.python.org/3/builtins/exceptions.html#EncodingWarning) when the locale-specific default encoding is used for opening files. See also PYTHONWARNDEFAULTENCODING.
