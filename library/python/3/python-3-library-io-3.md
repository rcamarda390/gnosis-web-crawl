---
title: "io — Core tools for working with streams: High-level module interface   io.DEFAULT_BUFFER_SIZE (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/io.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use io — Core tools for working with streams: High-level module interface   io.DEFAULT_BUFFER_SIZE (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-library-io.md
  - by-subject/python/3/python-3-library-io-2.md
  - by-subject/python/3/python-3-library-io-4.md
---

# io — Core tools for working with streams

> Source: https://docs.python.org/3/library/io.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use io — Core tools for working with streams: High-level module interface   io.DEFAULT_BUFFER_SIZE (cont. 1).

## High-level module interface   io.DEFAULT_BUFFER_SIZE (cont. 1)

In this example, an [EncodingWarning](https://docs.python.org/3/builtins/exceptions.html#EncodingWarning) is emitted for the caller of read_text().

See Text encoding for more information.

Added in version 3.10.

Changed in version 3.11: text_encoding() returns “utf-8” when UTF-8 mode is enabled and encoding is None.     exception io.BlockingIOError

This is a compatibility alias for the builtin BlockingIOError exception.    exception io.UnsupportedOperation

An exception inheriting [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) and [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) that is raised when an unsupported operation is called on a stream.

See also  [sys](by-subject/python/3/python-3-library-sys.md)

contains the standard IO streams: [sys.stdin](by-subject/python/3/python-3-library-sys.md), [sys.stdout](by-subject/python/3/python-3-library-sys.md), and [sys.stderr](by-subject/python/3/python-3-library-sys.md).

## Class hierarchy

The implementation of I/O streams is organized as a hierarchy of classes. First [abstract base classes](https://docs.python.org/3/glossary.html#term-abstract-base-class) (ABCs), which are used to specify the various categories of streams, then concrete classes providing the standard stream implementations.

Note

The abstract base classes also provide default implementations of some methods in order to help implementation of concrete stream classes. For example, BufferedIOBase provides unoptimized implementations of readinto() and readline().

At the top of the I/O hierarchy is the abstract base class IOBase. It defines the basic interface to a stream. Note, however, that there is no separation between reading and writing to streams; implementations are allowed to raise UnsupportedOperation if they do not support a given operation.

The RawIOBase ABC extends IOBase. It deals with the reading and writing of bytes to a stream. FileIO subclasses RawIOBase to provide an interface to files in the machine’s file system.

The BufferedIOBase ABC extends IOBase. It deals with buffering on a raw binary stream (RawIOBase). Its subclasses, BufferedWriter, BufferedReader, and BufferedRWPair buffer raw binary streams that are writable, readable, and both readable and writable, respectively. BufferedRandom provides a buffered interface to seekable streams. Another BufferedIOBase subclass, BytesIO, is a stream of in-memory bytes.

## Class hierarchy (cont. 1)

The TextIOBase ABC extends IOBase. It deals with streams whose bytes represent text, and handles encoding and decoding to and from strings. TextIOWrapper, which extends TextIOBase, is a buffered text interface to a buffered raw stream (BufferedIOBase). Finally, StringIO is an in-memory stream for text.

Argument names are not part of the specification, and only the arguments of [open()](https://docs.python.org/3/builtins/functions.html#open) are intended to be used as keyword arguments.

The following table summarizes the ABCs provided by the io module:

|  ABC |   Inherits |   Stub Methods |   Mixin Methods and Properties |
|  IOBase |   |   fileno, seek, and truncate |   close, closed, __enter__, __exit__, flush, isatty, __iter__, __next__, readable, readline, readlines, seekable, tell, writable, and writelines |
|  RawIOBase |   IOBase |   readinto and write |   Inherited IOBase methods, read, and readall |
|  BufferedIOBase |   IOBase |   detach, read, read1, and write |   Inherited IOBase methods, readinto, and readinto1 |
|  TextIOBase |   IOBase |   detach, read, readline, and write |   Inherited IOBase methods, encoding, errors, and newlines |
