---
title: "1. Command line and environment: 1.2. Environment variables (cont. 12)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/using/cmdline.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use 1. Command line and environment: 1.2. Environment variables (cont. 12)."
relates_to:
  - by-subject/python/3/python-3-using-cmdline.md
  - by-subject/python/3/python-3-using-cmdline-14.md
  - by-subject/python/3/python-3-using-cmdline-16.md
---

# 1. Command line and environment

> Source: https://docs.python.org/3/using/cmdline.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 1. Command line and environment: 1.2. Environment variables (cont. 12).

## 1.2. Environment variables (cont. 12)

Added in version 3.13.     PYTHON_BASIC_COMPLETER

If this variable is set to any value, PyREPL will use [rlcompleter](https://docs.python.org/3/library/rlcompleter.html#module-rlcompleter) to implement tab completion, instead of the default one which uses colors.

Added in version 3.15.     PYTHON_HISTORY

This environment variable can be used to set the location of a .python_history file (by default, it is .python_history in the user’s home directory).

Added in version 3.13.     PYTHON_GIL

If this variable is set to 1, the global interpreter lock (GIL) will be forced on. Setting it to 0 forces the GIL off (needs Python configured with the [--disable-gil](https://docs.python.org/3/using/configure.html#cmdoption-disable-gil) build option).

See also the -X gil command-line option, which takes precedence over this variable, and [Free-threaded CPython](https://docs.python.org/3/whatsnew/3.13.html#whatsnew313-free-threaded-cpython).

Added in version 3.13.     PYTHON_THREAD_INHERIT_CONTEXT

If this variable is set to 1 then [Thread](https://docs.python.org/3/library/threading.html#threading.Thread) will, by default, use a copy of context of the caller of Thread.start() when starting. Otherwise, new threads will start with an empty context. If unset, this variable defaults to 1 on free-threaded builds and to 0 otherwise. See also -X thread_inherit_context.

Added in version 3.14.     PYTHON_CONTEXT_AWARE_WARNINGS

If set to 1 then the [warnings.catch_warnings](https://docs.python.org/3/library/warnings.html#warnings.catch_warnings) context manager will use a [ContextVar](https://docs.python.org/3/library/contextvars.html#contextvars.ContextVar) to store warnings filter state. If unset, this variable defaults to 1 on free-threaded builds and to 0 otherwise. See -X context_aware_warnings.

Added in version 3.14.     PYTHON_PATHCONFIG_WARNINGS

## 1.2. Environment variables (cont. 13)

If true (1) then [The initialization of the sys.path module search path](https://docs.python.org/3/library/sys_path_init.html#sys-path-init) is allowed to log warnings into stderr. If false (0) suppress these warnings. Set to true by default. See also -X pathconfig_warnings.

Added in version 3.15.     PYTHON_JIT

On builds where experimental just-in-time compilation is available, this variable can force the JIT to be disabled (0) or enabled (1) at interpreter startup.

Added in version 3.13.     PYTHON_TLBC

If set to 1 enables thread-local bytecode. If set to 0 thread-local bytecode and the specializing interpreter are disabled. Only applies to builds configured with [--disable-gil](https://docs.python.org/3/using/configure.html#cmdoption-disable-gil).

See also the -X tlbc command-line option.

Added in version 3.14.     PYTHON_LAZY_IMPORTS

Controls lazy import behavior. Accepts two values: all makes all imports lazy by default, and normal (the default) respects the lazy keyword in source code.

See also the -X lazy_imports command-line option.

Added in version 3.15.
