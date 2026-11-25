---
title: "1. Command line and environment: 1.2.1. Debug-mode variables   PYTHONDUMPREFS"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/using/cmdline.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use 1. Command line and environment: 1.2.1. Debug-mode variables   PYTHONDUMPREFS."
relates_to:
  - by-subject/python/3/python-3-using-cmdline.md
  - by-subject/python/3/python-3-using-cmdline-15.md
---

# 1. Command line and environment

> Source: https://docs.python.org/3/using/cmdline.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 1. Command line and environment: 1.2.1. Debug-mode variables   PYTHONDUMPREFS.

## 1.2.1. Debug-mode variables   PYTHONDUMPREFS

If set, Python will dump objects and reference counts still alive after shutting down the interpreter.

Needs Python configured with the [--with-trace-refs](https://docs.python.org/3/using/configure.html#cmdoption-with-trace-refs) build option.    PYTHONDUMPREFSFILE

If set, Python will dump objects and reference counts still alive after shutting down the interpreter into a file under the path given as the value to this environment variable.

Needs Python configured with the [--with-trace-refs](https://docs.python.org/3/using/configure.html#cmdoption-with-trace-refs) build option.

Added in version 3.11.     PYTHON_PRESITE

If this variable is set to a module, that module will be imported early in the interpreter lifecycle, before the [site](https://docs.python.org/3/library/site.html#module-site) module is executed, and before the [__main__](https://docs.python.org/3/library/__main__.html#module-__main__) module is created. Therefore, the imported module is not treated as __main__.

This can be used to execute code early during Python initialization.

To import a submodule, use package.module as the value, like in an import statement.

See also the -X presite command-line option, which takes precedence over this variable.

Needs Python configured with the [--with-pydebug](https://docs.python.org/3/using/configure.html#cmdoption-with-pydebug) build option.

Changed in version 3.15: Accept also module:func entry point format.

Added in version 3.13.
