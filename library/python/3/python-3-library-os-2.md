---
title: "os — Miscellaneous operating system interfaces: File Names, Command Line Arguments, and Environment Variables"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: File Names, Command Line Arguments, and Environment Variables."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-3.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: File Names, Command Line Arguments, and Environment Variables.

## File Names, Command Line Arguments, and Environment Variables

In Python, file names, command line arguments, and environment variables are represented using the string type. On some systems, decoding these strings to and from bytes is necessary before passing them to the operating system. Python uses the [filesystem encoding and error handler](https://docs.python.org/3/glossary.html#term-filesystem-encoding-and-error-handler) to perform this conversion (see [sys.getfilesystemencoding()](by-subject/python/3/python-3-library-sys.md)).

The [filesystem encoding and error handler](https://docs.python.org/3/glossary.html#term-filesystem-encoding-and-error-handler) are configured at Python startup by the [PyConfig_Read()](https://docs.python.org/3/c-api/init_config.html#c.PyConfig_Read) function: see [filesystem_encoding](https://docs.python.org/3/c-api/init_config.html#c.PyConfig.filesystem_encoding) and [filesystem_errors](https://docs.python.org/3/c-api/init_config.html#c.PyConfig.filesystem_errors) members of [PyConfig](https://docs.python.org/3/c-api/init_config.html#c.PyConfig).

Changed in version 3.1: On some systems, conversion using the file system encoding may fail. In this case, Python uses the [surrogateescape encoding error handler](https://docs.python.org/3/library/codecs.html#surrogateescape), which means that undecodable bytes are replaced by a Unicode character U+DCxx on decoding, and these are again translated to the original byte on encoding.

The [file system encoding](https://docs.python.org/3/glossary.html#term-filesystem-encoding-and-error-handler) must guarantee to successfully decode all bytes below 128. If the file system encoding fails to provide this guarantee, API functions can raise [UnicodeError](https://docs.python.org/3/builtins/exceptions.html#UnicodeError).

See also the [locale encoding](https://docs.python.org/3/glossary.html#term-locale-encoding).

## Python UTF-8 Mode

Added in version 3.7: See [PEP 540](https://peps.python.org/pep-0540/) for more details.

Changed in version 3.15: Python UTF-8 mode is now enabled by default ([PEP 686](https://peps.python.org/pep-0686/)). It may be disabled by setting [PYTHONUTF8=0](by-subject/python/3/python-3-using-cmdline.md) as an environment variable or by using the [-X utf8=0](by-subject/python/3/python-3-using-cmdline.md) command line option.

The Python UTF-8 Mode ignores the [locale encoding](https://docs.python.org/3/glossary.html#term-locale-encoding) and forces the usage of the UTF-8 encoding:
- Use UTF-8 as the [filesystem encoding](https://docs.python.org/3/glossary.html#term-filesystem-encoding-and-error-handler).
- [sys.getfilesystemencoding()](by-subject/python/3/python-3-library-sys.md) returns 'utf-8'.
- [locale.getpreferredencoding()](https://docs.python.org/3/library/locale.html#locale.getpreferredencoding) returns 'utf-8' (the do_setlocale argument has no effect).
- [sys.stdin](by-subject/python/3/python-3-library-sys.md), [sys.stdout](by-subject/python/3/python-3-library-sys.md), and [sys.stderr](by-subject/python/3/python-3-library-sys.md) all use UTF-8 as their text encoding, with the surrogateescape [error handler](https://docs.python.org/3/library/codecs.html#error-handlers) being enabled for sys.stdin and sys.stdout (sys.stderr continues to use backslashreplace as it does in the default locale-aware mode)
- On Unix, os.device_encoding() returns 'utf-8' rather than the device encoding.

Note that the standard stream settings in UTF-8 mode can be overridden by [PYTHONIOENCODING](by-subject/python/3/python-3-using-cmdline.md) (just as they can be in the default locale-aware mode).
