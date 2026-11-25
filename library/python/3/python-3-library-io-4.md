---
title: "io — Core tools for working with streams: I/O base classes   class io.IOBase"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/io.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use io — Core tools for working with streams: I/O base classes   class io.IOBase."
relates_to:
  - by-subject/python/3/python-3-library-io.md
  - by-subject/python/3/python-3-library-io-3.md
  - by-subject/python/3/python-3-library-io-5.md
---

# io — Core tools for working with streams

> Source: https://docs.python.org/3/library/io.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use io — Core tools for working with streams: I/O base classes   class io.IOBase.

## I/O base classes   class io.IOBase

The abstract base class for all I/O classes.

This class provides empty abstract implementations for many methods that derived classes can override selectively; the default implementations represent a file that cannot be read, written or seeked.

Even though IOBase does not declare read() or write() because their signatures will vary, implementations and clients should consider those methods part of the interface. Also, implementations may raise a [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) (or UnsupportedOperation) when operations they do not support are called.

The basic type used for binary data read from or written to a file is [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes). Other [bytes-like objects](https://docs.python.org/3/glossary.html#term-bytes-like-object) are accepted as method arguments too. Text I/O classes work with [str](https://docs.python.org/3/builtins/stdtypes.html#str) data.

Note that calling any method (even inquiries) on a closed stream is undefined. Implementations may raise [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) in this case.

IOBase (and its subclasses) supports the iterator protocol, meaning that an IOBase object can be iterated over yielding the lines in a stream. Lines are defined slightly differently depending on whether the stream is a binary stream (yielding bytes), or a text stream (yielding character strings). See readline() below.

IOBase is also a context manager and therefore supports the [with](https://docs.python.org/3/reference/compound_stmts.html#with) statement. In this example, file is closed after the with statement’s suite is finished—even if an exception occurs:

```
with open('spam.txt', 'w') as file:
    file.write('Spam and eggs!')

```

IOBase provides these data attributes and methods:   close()

## I/O base classes   class io.IOBase (cont. 1)

Flush and close this stream. This method has no effect if the file is already closed. Once the file is closed, any operation on the file (e.g. reading or writing) will raise a [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError).

As a convenience, it is allowed to call this method more than once; only the first call, however, will have an effect.    closed

True if the stream is closed.    fileno()

Return the underlying file descriptor (an integer) of the stream if it exists. An [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) is raised if the IO object does not use a file descriptor.    flush()

Flush the write buffers of the stream if applicable. This does nothing for read-only and non-blocking streams.    isatty()

Return True if the stream is interactive (i.e., connected to a terminal/tty device).    readable()

Return True if the stream can be read from. If False, read() will raise [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError).    readline(size=-1, /)

Read and return one line from the stream. If size is specified, at most size bytes will be read.

The line terminator is always b'\n' for binary files; for text files, the newline argument to [open()](https://docs.python.org/3/builtins/functions.html#open) can be used to select the line terminator(s) recognized.    readlines(hint=-1, /)

Read and return a list of lines from the stream. hint can be specified to control the number of lines read: no more lines will be read if the total size (in bytes/characters) of all lines so far exceeds hint.

hint values of 0 or less, as well as None, are treated as no hint.

Note that it’s already possible to iterate on file objects using for line in file: ... without calling file.readlines().    seek(offset, whence=os.SEEK_SET, /)
