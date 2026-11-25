---
title: "sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 12)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sys.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 12)."
relates_to:
  - by-subject/python/3/python-3-library-sys.md
  - by-subject/python/3/python-3-library-sys-6.md
  - by-subject/python/3/python-3-library-sys-8.md
---

# sys — System-specific parameters and functions

> Source: https://docs.python.org/3/library/sys.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 12).

## sys — System-specific parameters and functions (continued 12)

Since exit() ultimately “only” raises an exception, it will only exit the process when called from the main thread, and the exception is not intercepted. Cleanup actions specified by [finally](https://docs.python.org/3/reference/compound_stmts.html#finally) clauses of [try](https://docs.python.org/3/reference/compound_stmts.html#try) statements are honored, and it is possible to intercept the exit attempt at an outer level.

Changed in version 3.6: If an error occurs in the cleanup after the Python interpreter has caught [SystemExit](https://docs.python.org/3/builtins/exceptions.html#SystemExit) (such as an error flushing buffered data in the standard streams), the exit status is changed to 120.     sys.flags

The [named tuple](https://docs.python.org/3/glossary.html#term-named-tuple) flags exposes the status of command line flags. Flags should only be accessed only by name and not by index. The attributes are read only.

## sys — System-specific parameters and functions (continued 13)

|   flags.debug   |   [-d](by-subject/python/3/python-3-using-cmdline.md) |
|   flags.inspect   |   [-i](by-subject/python/3/python-3-using-cmdline.md) |
|   flags.interactive   |   [-i](by-subject/python/3/python-3-using-cmdline.md) |
|   flags.isolated   |   [-I](by-subject/python/3/python-3-using-cmdline.md) |
|   flags.optimize   |   [-O](by-subject/python/3/python-3-using-cmdline.md) or [-OO](by-subject/python/3/python-3-using-cmdline.md) |
|   flags.dont_write_bytecode   |   [-B](by-subject/python/3/python-3-using-cmdline.md) |
|   flags.no_user_site   |   [-s](by-subject/python/3/python-3-using-cmdline.md) |
|   flags.no_site   |   [-S](by-subject/python/3/python-3-using-cmdline.md) |
|   flags.ignore_environment   |   [-E](by-subject/python/3/python-3-using-cmdline.md) |
|   flags.verbose   |   [-v](by-subject/python/3/python-3-using-cmdline.md) |
|   flags.bytes_warning   |   [-b](by-subject/python/3/python-3-using-cmdline.md) |
|   flags.quiet   |   [-q](by-subject/python/3/python-3-using-cmdline.md) |
|   flags.hash_randomization   |   [-R](by-subject/python/3/python-3-using-cmdline.md) |
|   flags.dev_mode   |   [-X dev](by-subject/python/3/python-3-using-cmdline.md) ([Python Development Mode](https://docs.python.org/3/library/devmode.html#devmode)) |
|   flags.utf8_mode   |   [-X utf8](by-subject/python/3/python-3-using-cmdline.md) |
|   flags.safe_path   |   [-P](by-subject/python/3/python-3-using-cmdline.md) |
|   flags.int_max_str_digits   |   [-X int_max_str_digits](by-subject/python/3/python-3-using-cmdline.md) ([integer string conversion length limitation](https://docs.python.org/3/builtins/stdtypes.html#int-max-str-digits)) |
|   flags.warn_default_encoding   |   [-X warn_default_encoding](by-subject/python/3/python-3-using-cmdline.md) |
|   flags.gil   |   [-X gil](by-subject/python/3/python-3-using-cmdline.md) and [PYTHON_GIL](by-subject/python/3/python-3-using-cmdline.md) |
|   flags.thread_inherit_context   |   [-X thread_inherit_context](by-subject/python/3/python-3-using-cmdline.md) and [PYTHON_THREAD_INHERIT_CONTEXT](by-subject/python/3/python-3-using-cmdline.md) |
