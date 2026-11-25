---
title: "1. Command line and environment: 1.2. Environment variables"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/using/cmdline.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use 1. Command line and environment: 1.2. Environment variables."
relates_to:
  - by-subject/python/3/python-3-using-cmdline.md
  - by-subject/python/3/python-3-using-cmdline-8.md
  - by-subject/python/3/python-3-using-cmdline-10.md
---

# 1. Command line and environment

> Source: https://docs.python.org/3/using/cmdline.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 1. Command line and environment: 1.2. Environment variables.

## 1.2. Environment variables

These environment variables influence Python’s behavior, they are processed before the command-line switches other than -E or -I. It is customary that command-line switches override environmental variables where there is a conflict.   PYTHONHOME

Change the location of the standard Python libraries. By default, the libraries are searched in prefix/lib/pythonversion and exec_prefix/lib/pythonversion, where prefix and exec_prefix are installation-dependent directories, both defaulting to /usr/local.

When PYTHONHOME is set to a single directory, its value replaces both prefix and exec_prefix. To specify different values for these, set PYTHONHOME to prefix:exec_prefix.    PYTHONPATH

Augment the default search path for module files. The format is the same as the shell’s PATH: one or more directory pathnames separated by [os.pathsep](by-subject/python/3/python-3-library-os.md) (e.g. colons on Unix or semicolons on Windows). Non-existent directories are silently ignored.

In addition to normal directories, individual PYTHONPATH entries may refer to zipfiles containing pure Python modules (in either source or compiled form). Extension modules cannot be imported from zipfiles.

The default search path is installation dependent, but generally begins with prefix/lib/pythonversion (see PYTHONHOME above). It is always appended to PYTHONPATH.

An additional directory will be inserted in the search path in front of PYTHONPATH as described above under Interface options. The search path can be manipulated from within a Python program as the variable [sys.path](by-subject/python/3/python-3-library-sys.md).    PYTHONSAFEPATH

If this is set to a non-empty string, don’t prepend a potentially unsafe path [sys._path0](by-subject/python/3/python-3-library-sys.md) to [sys.path](by-subject/python/3/python-3-library-sys.md).

See also the -P option.

## 1.2. Environment variables (cont. 1)

Added in version 3.11.     PYTHONPLATLIBDIR

If this is set to a non-empty string, it overrides the [sys.platlibdir](by-subject/python/3/python-3-library-sys.md) value.

Added in version 3.9.     PYTHONSTARTUP

If this is the name of a readable file, the Python commands in that file are executed before the first prompt is displayed in interactive mode. The file is executed in the same namespace where interactive commands are executed so that objects defined or imported in it can be used without qualification in the interactive session. You can also change the prompts [sys.ps1](by-subject/python/3/python-3-library-sys.md) and [sys.ps2](by-subject/python/3/python-3-library-sys.md) and the hook [sys.__interactivehook__](by-subject/python/3/python-3-library-sys.md) in this file.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) cpython.run_startup with the filename as the argument when called on startup.     PYTHONOPTIMIZE

If this is set to a non-empty string it is equivalent to specifying the -O option. If set to an integer, it is equivalent to specifying -O multiple times.    PYTHONBREAKPOINT

If this is set, it names a callable using dotted-path notation. The module containing the callable will be imported and then the callable will be run by the default implementation of [sys.breakpointhook()](by-subject/python/3/python-3-library-sys.md) which itself is called by built-in [breakpoint()](https://docs.python.org/3/builtins/functions.html#breakpoint). If not set, or set to the empty string, it is equivalent to the value “pdb.set_trace”. Setting this to the string “0” causes the default implementation of sys.breakpointhook() to do nothing but return immediately.

Added in version 3.7.     PYTHONDEBUG

If this is set to a non-empty string it is equivalent to specifying the -d option. If set to an integer, it is equivalent to specifying -d multiple times.

This environment variable requires a [debug build of Python](https://docs.python.org/3/using/configure.html#debug-build), otherwise it’s ignored.    PYTHONINSPECT
