---
title: "io — Core tools for working with streams: Text I/O   class io.TextIOBase"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/io.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use io — Core tools for working with streams: Text I/O   class io.TextIOBase."
relates_to:
  - by-subject/python/3/python-3-library-io.md
  - by-subject/python/3/python-3-library-io-9.md
  - by-subject/python/3/python-3-library-io-11.md
---

# io — Core tools for working with streams

> Source: https://docs.python.org/3/library/io.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use io — Core tools for working with streams: Text I/O   class io.TextIOBase.

## Text I/O   class io.TextIOBase

Base class for text streams. This class provides a character and line based interface to stream I/O. It inherits from IOBase.

TextIOBase provides or overrides these data attributes and methods in addition to those from IOBase:   encoding

The name of the encoding used to decode the stream’s bytes into strings, and to encode strings into bytes.    errors

The error setting of the decoder or encoder.    newlines

A string, a tuple of strings, or None, indicating the newlines translated so far. Depending on the implementation and the initial constructor flags, this may not be available.    buffer

The underlying binary buffer (a BufferedIOBase or RawIOBase instance) that TextIOBase deals with. This is not part of the TextIOBase API and may not exist in some implementations.    detach()

Separate the underlying binary buffer from the TextIOBase and return it.

After the underlying buffer has been detached, the TextIOBase is in an unusable state.

Some TextIOBase implementations, like StringIO, may not have the concept of an underlying buffer and calling this method will raise UnsupportedOperation.

Added in version 3.1.     read(size=-1, /)

Read and return at most size characters from the stream as a single [str](https://docs.python.org/3/builtins/stdtypes.html#str). If size is negative or None, reads until EOF.    readline(size=-1, /)

Read until newline or EOF and return a single [str](https://docs.python.org/3/builtins/stdtypes.html#str). If the stream is already at EOF, an empty string is returned.

If size is specified, at most size characters will be read.    seek(offset, whence=SEEK_SET, /)

## Text I/O   class io.TextIOBase (cont. 1)

Change the stream position to the given offset. Behaviour depends on the whence parameter. The default value for whence is SEEK_SET.
- SEEK_SET or 0: seek from the start of the stream (the default); offset must either be a number returned by TextIOBase.tell(), or zero. Any other offset value produces undefined behaviour.
- SEEK_CUR or 1: “seek” to the current position; offset must be zero, which is a no-operation (all other values are unsupported).
- SEEK_END or 2: seek to the end of the stream; offset must be zero (all other values are unsupported).

Return the new absolute position as an opaque number.

Added in version 3.1: The SEEK_* constants.     tell()

Return the current stream position as an opaque number. The number does not usually represent a number of bytes in the underlying binary storage.    write(s, /)

Write the string s to the stream and return the number of characters written.     class io.TextIOWrapper(buffer, encoding=None, errors=None, newline=None, line_buffering=False, write_through=False)

A buffered text stream providing higher-level access to a BufferedIOBase buffered binary stream. It inherits from TextIOBase.

encoding gives the name of the encoding that the stream will be decoded or encoded with. This defaults to UTF-8; if [UTF-8 Mode](by-subject/python/3/python-3-library-os.md) is disabled, it defaults to [locale.getencoding()](https://docs.python.org/3/library/locale.html#locale.getencoding). encoding="locale" can be used to specify the current locale’s encoding explicitly. See Text encoding for more information.
