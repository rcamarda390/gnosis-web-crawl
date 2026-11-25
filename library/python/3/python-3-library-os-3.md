---
title: "os — Miscellaneous operating system interfaces: Python UTF-8 Mode (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Python UTF-8 Mode (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-2.md
  - by-subject/python/3/python-3-library-os-4.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Python UTF-8 Mode (cont. 1).

## Python UTF-8 Mode (cont. 1)

As a consequence of the changes in those lower level APIs, other higher level APIs also exhibit different default behaviours:
- Command line arguments, environment variables and filenames are decoded to text using the UTF-8 encoding.
- os.fsdecode() and os.fsencode() use the UTF-8 encoding.
- [open()](https://docs.python.org/3/builtins/functions.html#open), [io.open()](by-subject/python/3/python-3-library-io.md), and [codecs.open()](https://docs.python.org/3/library/codecs.html#codecs.open) use the UTF-8 encoding by default. However, they still use the strict error handler by default so that attempting to open a binary file in text mode is likely to raise an exception rather than producing nonsense data.

The Python UTF-8 Mode is enabled by default. It can be disabled using the [-X utf8=0](by-subject/python/3/python-3-using-cmdline.md) command line option or the [PYTHONUTF8=0](by-subject/python/3/python-3-using-cmdline.md) environment variable. The Python UTF-8 Mode can only be disabled at Python startup. Its value can be read from [sys.flags.utf8_mode](by-subject/python/3/python-3-library-sys.md).

If the UTF-8 mode is disabled, the interpreter defaults to using the current locale settings, unless the current locale is identified as a legacy ASCII-based locale (as described for [PYTHONCOERCECLOCALE](by-subject/python/3/python-3-using-cmdline.md)), and locale coercion is either disabled or fails. In such legacy locales, the interpreter will default to enabling UTF-8 mode unless explicitly instructed not to do so.

See also the [UTF-8 mode on Windows](https://docs.python.org/3/using/windows.html#win-utf8-mode) and the [filesystem encoding and error handler](https://docs.python.org/3/glossary.html#term-filesystem-encoding-and-error-handler).

## Process Parameters

These functions and data items provide information and operate on the current process and user.   os.ctermid()

Return the filename corresponding to the controlling terminal of the process.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.     os.environ

A [mapping](https://docs.python.org/3/glossary.html#term-mapping) object where keys and values are strings that represent the process environment. For example, environ['HOME'] is the pathname of your home directory (on some platforms), and is equivalent to getenv("HOME") in C.

This mapping is captured the first time the os module is imported, typically during Python startup as part of processing site.py. Changes to the environment made after this time are not reflected in os.environ, except for changes made by modifying os.environ directly.

This mapping may be used to modify the environment as well as query the environment. putenv() will be called automatically when the mapping is modified.

On Unix, keys and values use [sys.getfilesystemencoding()](by-subject/python/3/python-3-library-sys.md) and 'surrogateescape' error handler. Use environb if you would like to use a different encoding.

On Windows, the keys are converted to uppercase. This also applies when getting, setting, or deleting an item. For example, environ['monty'] = 'python' maps the key 'MONTY' to the value 'python'.

Note

Calling putenv() directly does not change os.environ, so it’s better to modify os.environ.

Note

On some platforms, including FreeBSD and macOS, setting environ may cause memory leaks. Refer to the system documentation for putenv().

You can delete items in this mapping to unset environment variables. unsetenv() will be called automatically when an item is deleted from os.environ, and when one of the [pop()](https://docs.python.org/3/builtins/stdtypes.html#dict.pop) or [clear()](https://docs.python.org/3/builtins/stdtypes.html#dict.clear) methods is called.
