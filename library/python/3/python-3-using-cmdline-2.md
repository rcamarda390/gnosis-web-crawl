---
title: "1. Command line and environment: 1.1.1. Interface options (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/using/cmdline.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use 1. Command line and environment: 1.1.1. Interface options (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-using-cmdline.md
  - by-subject/python/3/python-3-using-cmdline-3.md
---

# 1. Command line and environment

> Source: https://docs.python.org/3/using/cmdline.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 1. Command line and environment: 1.1.1. Interface options (cont. 1).

## 1.1.1. Interface options (cont. 1)

Locate the module using the standard import mechanism and execute its contents as the [__main__](https://docs.python.org/3/library/__main__.html#module-__main__) module.

Since the argument is a module name, you must not give a file extension (.py). The module name should be a valid absolute Python module name, but the implementation may not always enforce this (e.g. it may allow you to use a name that includes a hyphen).

Package names (including namespace packages) are also permitted. When a package name is supplied instead of a normal module, the interpreter will execute <pkg>.__main__ as the main module. This behaviour is deliberately similar to the handling of directories and zipfiles that are passed to the interpreter as the script argument.

Note

This option cannot be used with built-in modules and extension modules written in C, since they do not have Python module files. However, it can still be used for precompiled modules, even if the original source file is not available.

If this option is given, the first element of [sys.argv](by-subject/python/3/python-3-library-sys.md) will be the full path to the module file (while the module file is being located, the first element will be set to "-m"). As with the -c option, the current directory will be added to the start of [sys.path](by-subject/python/3/python-3-library-sys.md).

-I option can be used to run the script in isolated mode where [sys.path](by-subject/python/3/python-3-library-sys.md) contains neither the current directory nor the user’s site-packages directory. All PYTHON* environment variables are ignored, too.

Many standard library modules contain code that is invoked on their execution as a script. An example is the [timeit](https://docs.python.org/3/library/timeit.html#module-timeit) module:

```
python -m timeit -s "setup here" "benchmarked code here"
python -m timeit -h # for details

```

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) cpython.run_module with argument module-name.

## 1.1.1. Interface options (cont. 2)

See also  [runpy.run_module()](https://docs.python.org/3/library/runpy.html#runpy.run_module)

Equivalent functionality directly available to Python code

[PEP 338](https://peps.python.org/pep-0338/) – Executing modules as scripts

Changed in version 3.1: Supply the package name to run a __main__ submodule.

Changed in version 3.4: namespace packages are also supported     -

Read commands from standard input ([sys.stdin](by-subject/python/3/python-3-library-sys.md)). If standard input is a terminal, -i is implied.

If this option is given, the first element of [sys.argv](by-subject/python/3/python-3-library-sys.md) will be "-" and the current directory will be added to the start of [sys.path](by-subject/python/3/python-3-library-sys.md).

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) cpython.run_stdin with no arguments.    <script>

Execute the Python code contained in script, which must be a filesystem path (absolute or relative) referring to either a Python file, a directory containing a __main__.py file, or a zipfile containing a __main__.py file.

If this option is given, the first element of [sys.argv](by-subject/python/3/python-3-library-sys.md) will be the script name as given on the command line.

If the script name refers directly to a Python file, the directory containing that file is added to the start of [sys.path](by-subject/python/3/python-3-library-sys.md), and the file is executed as the [__main__](https://docs.python.org/3/library/__main__.html#module-__main__) module.

If the script name refers to a directory or zipfile, the script name is added to the start of [sys.path](by-subject/python/3/python-3-library-sys.md) and the __main__.py file in that location is executed as the [__main__](https://docs.python.org/3/library/__main__.html#module-__main__) module.

-I option can be used to run the script in isolated mode where [sys.path](by-subject/python/3/python-3-library-sys.md) contains neither the script’s directory nor the user’s site-packages directory. All PYTHON* environment variables are ignored, too.
