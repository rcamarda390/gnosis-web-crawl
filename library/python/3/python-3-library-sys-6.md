---
title: "sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 10)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sys.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 10)."
relates_to:
  - by-subject/python/3/python-3-library-sys.md
  - by-subject/python/3/python-3-library-sys-5.md
  - by-subject/python/3/python-3-library-sys-7.md
---

# sys — System-specific parameters and functions

> Source: https://docs.python.org/3/library/sys.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 10).

## sys — System-specific parameters and functions (continued 10)

This function returns the old-style representation of the handled exception. If an exception e is currently handled (so exception() would return e), exc_info() returns the tuple (type(e), e, e.__traceback__). That is, a tuple containing the type of the exception (a subclass of [BaseException](https://docs.python.org/3/builtins/exceptions.html#BaseException)), the exception itself, and a [traceback object](https://docs.python.org/3/reference/datamodel.html#traceback-objects) which typically encapsulates the call stack at the point where the exception last occurred.

If no exception is being handled anywhere on the stack, this function return a tuple containing three None values.

Changed in version 3.11: The type and traceback fields are now derived from the value (the exception instance), so when an exception is modified while it is being handled, the changes are reflected in the results of subsequent calls to exc_info().     sys.exec_prefix

A string giving the site-specific directory prefix where the platform-dependent Python files are installed; by default, this is also '/usr/local'. This can be set at build time with the --exec-prefix argument to the configure script. Specifically, all configuration files (e.g. the pyconfig.h header file) are installed in the directory exec_prefix/lib/pythonX.Y/config, and shared library modules are installed in exec_prefix/lib/pythonX.Y/lib-dynload, where X.Y is the version number of Python, for example 3.2.

Note

If a [virtual environment](by-subject/python/3/python-3-library-venv.md) is in effect, this exec_prefix will point to the virtual environment. The value for the Python installation will still be available, via base_exec_prefix. Refer to [Virtual Environments](https://docs.python.org/3/library/sys_path_init.html#sys-path-init-virtual-environments) for more information.

## sys — System-specific parameters and functions (continued 11)

Changed in version 3.14: When running under a [virtual environment](by-subject/python/3/python-3-library-venv.md), prefix and exec_prefix are now set to the virtual environment prefix by the [path initialization](https://docs.python.org/3/library/sys_path_init.html#sys-path-init), instead of [site](https://docs.python.org/3/library/site.html#module-site). This means that prefix and exec_prefix always point to the virtual environment, even when site is disabled ([-S](by-subject/python/3/python-3-using-cmdline.md)).     sys.executable

A string giving the absolute path of the executable binary for the Python interpreter, on systems where this makes sense. If Python is unable to retrieve the real path to its executable, sys.executable will be an empty string or None.    sys.exit([arg])

Raise a [SystemExit](https://docs.python.org/3/builtins/exceptions.html#SystemExit) exception, signaling an intention to exit the interpreter.

The optional argument arg can be an integer giving the exit status (defaulting to zero), or another type of object. If it is an integer, zero is considered “successful termination” and any nonzero value is considered “abnormal termination” by shells and the like. Most systems require it to be in the range 0–127, and produce undefined results otherwise. Some systems have a convention for assigning specific meanings to specific exit codes, but these are generally underdeveloped; Unix programs generally use 2 for command line syntax errors and 1 for all other kinds of errors. If another type of object is passed, None is equivalent to passing zero, and any other object is printed to stderr and results in an exit code of 1. In particular, sys.exit("some error message") is a quick way to exit a program when an error occurs.
