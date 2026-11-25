---
title: "io — Core tools for working with streams: Text I/O   class io.TextIOBase (cont. 2)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/io.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use io — Core tools for working with streams: Text I/O   class io.TextIOBase (cont. 2)."
relates_to:
  - by-subject/python/3/python-3-library-io.md
  - by-subject/python/3/python-3-library-io-10.md
  - by-subject/python/3/python-3-library-io-12.md
---

# io — Core tools for working with streams

> Source: https://docs.python.org/3/library/io.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use io — Core tools for working with streams: Text I/O   class io.TextIOBase (cont. 2).

## Text I/O   class io.TextIOBase (cont. 2)

errors is an optional string that specifies how encoding and decoding errors are to be handled. Pass 'strict' to raise a [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) exception if there is an encoding error (the default of None has the same effect), or pass 'ignore' to ignore errors. (Note that ignoring encoding errors can lead to data loss.) 'replace' causes a replacement marker (such as '?') to be inserted where there is malformed data. 'backslashreplace' causes malformed data to be replaced by a backslashed escape sequence. When writing, 'xmlcharrefreplace' (replace with the appropriate XML character reference) or 'namereplace' (replace with \N{...} escape sequences) can be used. Any other error handling name that has been registered with [codecs.register_error()](https://docs.python.org/3/library/codecs.html#codecs.register_error) is also valid.

newline controls how line endings are handled. It can be None, '', '\n', '\r', and '\r\n'. It works as follows:
- When reading input from the stream, if newline is None, [universal newlines](https://docs.python.org/3/glossary.html#term-universal-newlines) mode is enabled. Lines in the input can end in '\n', '\r', or '\r\n', and these are translated into '\n' before being returned to the caller. If newline is '', universal newlines mode is enabled, but line endings are returned to the caller untranslated. If newline has any of the other legal values, input lines are only terminated by the given string, and the line ending is returned to the caller untranslated.
- When writing output to the stream, if newline is None, any '\n' characters written are translated to the system default line separator, [os.linesep](by-subject/python/3/python-3-library-os.md). If newline is '' or '\n', no translation takes place. If newline is any of the other legal values, any '\n' characters written are translated to the given string.

If line_buffering is True, flush() is implied when a call to write contains a newline character or a carriage return.

## Text I/O   class io.TextIOBase (cont. 3)

If write_through is True, calls to write() are guaranteed not to be buffered: any data written on the TextIOWrapper object is immediately handled to its underlying binary buffer.

Changed in version 3.3: The write_through argument has been added.

Changed in version 3.3: The default encoding is now locale.getpreferredencoding(False) instead of locale.getpreferredencoding(). Don’t change temporary the locale encoding using [locale.setlocale()](https://docs.python.org/3/library/locale.html#locale.setlocale), use the current locale encoding instead of the user preferred encoding.

Changed in version 3.10: The encoding argument now supports the "locale" dummy encoding name.

Note

When the underlying raw stream is non-blocking, a [BlockingIOError](https://docs.python.org/3/builtins/exceptions.html#BlockingIOError) may be raised if a read operation cannot be completed immediately.

TextIOWrapper provides these data attributes and methods in addition to those from TextIOBase and IOBase:   line_buffering

Whether line buffering is enabled.    write_through

Whether writes are passed immediately to the underlying binary buffer.

Added in version 3.7.     reconfigure(*, encoding=None, errors=None, newline=None, line_buffering=None, write_through=None)

Reconfigure this text stream using new settings for encoding, errors, newline, line_buffering and write_through.

Parameters not specified keep current settings, except errors='strict' is used when encoding is specified but errors is not specified.

It is not possible to change the encoding or newline if some data has already been read from the stream. On the other hand, changing encoding after write is possible.

This method does an implicit stream flush before setting the new parameters.

Added in version 3.7.

Changed in version 3.11: The method supports encoding="locale" option.     seek(cookie, whence=os.SEEK_SET, /)

Set the stream position. Return the new stream position as an [int](https://docs.python.org/3/builtins/functions.html#int).
