---
title: "io — Core tools for working with streams: Text I/O   class io.TextIOBase (cont. 4)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/io.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use io — Core tools for working with streams: Text I/O   class io.TextIOBase (cont. 4)."
relates_to:
  - by-subject/python/3/python-3-library-io.md
  - by-subject/python/3/python-3-library-io-11.md
  - by-subject/python/3/python-3-library-io-13.md
---

# io — Core tools for working with streams

> Source: https://docs.python.org/3/library/io.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use io — Core tools for working with streams: Text I/O   class io.TextIOBase (cont. 4).

## Text I/O   class io.TextIOBase (cont. 4)

Four operations are supported, given by the following argument combinations:
- seek(0, SEEK_SET): Rewind to the start of the stream.
- seek(cookie, SEEK_SET): Restore a previous position; cookie must be a number returned by tell().
- seek(0, SEEK_END): Fast-forward to the end of the stream.
- seek(0, SEEK_CUR): Leave the current stream position unchanged.

Any other argument combinations are invalid, and may raise exceptions.

See also

[os.SEEK_SET](by-subject/python/3/python-3-library-os.md), [os.SEEK_CUR](by-subject/python/3/python-3-library-os.md), and [os.SEEK_END](by-subject/python/3/python-3-library-os.md).     tell()

Return the stream position as an opaque number. The return value of tell() can be given as input to seek(), to restore a previous stream position.     class io.StringIO(initial_value='', newline='\n')

A text stream using an in-memory text buffer. It inherits from TextIOBase.

The text buffer is discarded when the close() method is called.

The initial value of the buffer can be set by providing initial_value. If newline translation is enabled, newlines will be encoded as if by write(). The stream is positioned at the start of the buffer which emulates opening an existing file in a w+ mode, making it ready for an immediate write from the beginning or for a write that would overwrite the initial value. To emulate opening a file in an a+ mode ready for appending, use f.seek(0, io.SEEK_END) to reposition the stream at the end of the buffer.

The newline argument works like that of TextIOWrapper, except that when writing output to the stream, if newline is None, newlines are written as \n on all platforms.

StringIO provides this method in addition to those from TextIOBase and IOBase:   getvalue()

## Text I/O   class io.TextIOBase (cont. 5)

Return a [str](https://docs.python.org/3/builtins/stdtypes.html#str) containing the entire contents of the buffer. Newlines are decoded as if by read(), although the stream position is not changed.

Example usage:

```
import io

output = io.StringIO()
output.write('First line.\n')
print('Second line.', file=output)

# Retrieve file contents -- this will be
# 'First line.\nSecond line.\n'
contents = output.getvalue()

# Close object and discard memory buffer --
# .getvalue() will now raise an exception.
output.close()

```

     class io.IncrementalNewlineDecoder

A helper codec that decodes newlines for [universal newlines](https://docs.python.org/3/glossary.html#term-universal-newlines) mode. It inherits from [codecs.IncrementalDecoder](https://docs.python.org/3/library/codecs.html#codecs.IncrementalDecoder).

## Static typing

The following protocols can be used for annotating function and method arguments for simple stream reading or writing operations. They are decorated with [@typing.runtime_checkable](by-subject/python/3/python-3-library-typing.md).   class io.Reader[T]

Generic protocol for reading from a file or other input stream. T will usually be [str](https://docs.python.org/3/builtins/stdtypes.html#str) or [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes), but can be any type that is read from the stream.

Added in version 3.14.    read()  read(size, /)

Read data from the input stream and return it. If size is specified, it should be an integer, and at most size items (bytes/characters) will be read.

For example:

```
def read_it(reader: Reader[str]):
    data = reader.read(11)
    assert isinstance(data, str)

```

     class io.Writer[T]

Generic protocol for writing to a file or other output stream. T will usually be [str](https://docs.python.org/3/builtins/stdtypes.html#str) or [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes), but can be any type that can be written to the stream.

Added in version 3.14.    write(data, /)

Write data to the output stream and return the number of items (bytes/characters) written.

For example:

```
def write_binary(writer: Writer[bytes]):
    writer.write(b"Hello world!\n")

```

See [ABCs and Protocols for working with I/O](by-subject/python/3/python-3-library-typing.md) for other I/O related protocols and classes that can be used for static type checking.
