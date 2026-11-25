---
title: "io — Core tools for working with streams: Text encoding"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/io.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use io — Core tools for working with streams: Text encoding."
relates_to:
  - by-subject/python/3/python-3-library-io.md
  - by-subject/python/3/python-3-library-io-3.md
---

# io — Core tools for working with streams

> Source: https://docs.python.org/3/library/io.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use io — Core tools for working with streams: Text encoding.

## Text encoding

The default encoding of TextIOWrapper and [open()](https://docs.python.org/3/builtins/functions.html#open) is UTF-8. If [Python UTF-8 Mode](by-subject/python/3/python-3-library-os.md) is disabled, the default encoding is locale-specific ([locale.getencoding()](https://docs.python.org/3/library/locale.html#locale.getencoding)).

See also  [Python UTF-8 Mode](by-subject/python/3/python-3-library-os.md)

Python UTF-8 Mode ignores the locale encoding and forces the use of UTF-8.  [PEP 686](https://peps.python.org/pep-0686/)

Python 3.15 made [Python UTF-8 Mode](by-subject/python/3/python-3-library-os.md) the default.

### Opt-in EncodingWarning

Added in version 3.10: See [PEP 597](https://peps.python.org/pep-0597/) for more details.

To find where the default encoding is used, you can enable the [-X warn_default_encoding](by-subject/python/3/python-3-using-cmdline.md) command line option or set the [PYTHONWARNDEFAULTENCODING](by-subject/python/3/python-3-using-cmdline.md) environment variable, which will emit an [EncodingWarning](https://docs.python.org/3/builtins/exceptions.html#EncodingWarning) when the default encoding is used.

If you are providing an API that uses [open()](https://docs.python.org/3/builtins/functions.html#open) or TextIOWrapper and passes encoding=None as a parameter, you can use text_encoding() so that callers of the API will emit an [EncodingWarning](https://docs.python.org/3/builtins/exceptions.html#EncodingWarning) if they don’t pass an encoding. However, please consider using UTF-8 by default (i.e. encoding="utf-8") for new APIs.

## High-level module interface   io.DEFAULT_BUFFER_SIZE

An int containing the default buffer size used by the module’s buffered I/O classes. [open()](https://docs.python.org/3/builtins/functions.html#open) uses the file’s blksize (as obtained by [os.stat()](by-subject/python/3/python-3-library-os.md)) if possible.    io.open(file, mode='r', buffering=-1, encoding=None, errors=None, newline=None, closefd=True, opener=None)

This is an alias for the builtin open() function.

This function raises an [auditing event](by-subject/python/3/python-3-library-sys.md) open with arguments path, mode and flags. The mode and flags arguments may have been modified or inferred from the original call.     io.open_code(path)

Opens the provided file with mode 'rb'. This function should be used when the intent is to treat the contents as executable code.

path should be a [str](https://docs.python.org/3/builtins/stdtypes.html#str) and an absolute path.

The behavior of this function may be overridden by an earlier call to the [PyFile_SetOpenCodeHook()](https://docs.python.org/3/c-api/file.html#c.PyFile_SetOpenCodeHook). However, assuming that path is a [str](https://docs.python.org/3/builtins/stdtypes.html#str) and an absolute path, open_code(path) should always behave the same as open(path, 'rb'). Overriding the behavior is intended for additional validation or preprocessing of the file.

Added in version 3.8.     io.text_encoding(encoding, stacklevel=2, /)

This is a helper function for callables that use [open()](https://docs.python.org/3/builtins/functions.html#open) or TextIOWrapper and have an encoding=None parameter.

This function returns encoding if it is not None. Otherwise, it returns "locale" or "utf-8" depending on [UTF-8 Mode](by-subject/python/3/python-3-library-os.md).

This function emits an [EncodingWarning](https://docs.python.org/3/builtins/exceptions.html#EncodingWarning) if [sys.flags.warn_default_encoding](by-subject/python/3/python-3-library-sys.md) is true and encoding is None. stacklevel specifies where the warning is emitted. For example:

```
def read_text(path, encoding=None):
    encoding = io.text_encoding(encoding)  # stacklevel=2
    with open(path, encoding=encoding) as f:
        return f.read()

```
