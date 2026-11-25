---
title: "1. Command line and environment: 1.1.3. Miscellaneous options   -b (cont. 9)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/using/cmdline.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use 1. Command line and environment: 1.1.3. Miscellaneous options   -b (cont. 9)."
relates_to:
  - by-subject/python/3/python-3-using-cmdline.md
  - by-subject/python/3/python-3-using-cmdline-7.md
  - by-subject/python/3/python-3-using-cmdline-9.md
---

# 1. Command line and environment

> Source: https://docs.python.org/3/using/cmdline.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 1. Command line and environment: 1.1.3. Miscellaneous options   -b (cont. 9).

## 1.1.3. Miscellaneous options   -b (cont. 9)

Added in version 3.13.
- -X thread_inherit_context=0,1 causes [Thread](https://docs.python.org/3/library/threading.html#threading.Thread) to, by default, use a copy of context of the caller of Thread.start() when starting. Otherwise, threads will start with an empty context. If unset, the value of this option defaults to 1 on free-threaded builds and to 0 otherwise. See also PYTHON_THREAD_INHERIT_CONTEXT.

Added in version 3.14.
- -X context_aware_warnings=0,1 causes the [warnings.catch_warnings](https://docs.python.org/3/library/warnings.html#warnings.catch_warnings) context manager to use a [ContextVar](https://docs.python.org/3/library/contextvars.html#contextvars.ContextVar) to store warnings filter state. If unset, the value of this option defaults to 1 on free-threaded builds and to 0 otherwise. See also PYTHON_CONTEXT_AWARE_WARNINGS.

Added in version 3.14.
- -X pathconfig_warnings=0,1 if true (1) then [The initialization of the sys.path module search path](https://docs.python.org/3/library/sys_path_init.html#sys-path-init) is allowed to log warnings into stderr. If false (0) suppress these warnings. Set to true by default. See also PYTHON_PATHCONFIG_WARNINGS.

Added in version 3.15.
- -X tlbc=0,1 enables (1, the default) or disables (0) thread-local bytecode in builds configured with [--disable-gil](https://docs.python.org/3/using/configure.html#cmdoption-disable-gil). When disabled, this also disables the specializing interpreter. See also PYTHON_TLBC.

Added in version 3.14.
- -X lazy_imports=all,normal controls lazy import behavior. all makes all imports lazy by default, and normal (the default) respects the lazy keyword in source code. See also PYTHON_LAZY_IMPORTS.

Added in version 3.15.

It also allows passing arbitrary values and retrieving them through the [sys._xoptions](by-subject/python/3/python-3-library-sys.md) dictionary.

Added in version 3.2.

## 1.1.3. Miscellaneous options   -b (cont. 10)

Changed in version 3.9: Removed the -X showalloccount option.

Changed in version 3.10: Removed the -X oldparser option.

Removed in version 3.14: -J is no longer reserved for use by [Jython](https://www.jython.org/), and now has no special meaning.

## 1.1.4. Controlling color

The Python interpreter is configured by default to use colors to highlight output in certain situations such as when displaying tracebacks. This behavior can be controlled by setting different environment variables.

Setting the environment variable TERM to dumb will disable color.

If the [FORCE_COLOR](https://force-color.org/) environment variable is set, then color will be enabled regardless of the value of TERM. This is useful on CI systems which aren’t terminals but can still display ANSI escape sequences.

If the [NO_COLOR](https://no-color.org/) environment variable is set, Python will disable all color in the output. This takes precedence over FORCE_COLOR.

All these environment variables are used also by other tools to control color output. To control the color output only in the Python interpreter, the PYTHON_COLORS environment variable can be used. This variable takes precedence over NO_COLOR, which in turn takes precedence over FORCE_COLOR.
