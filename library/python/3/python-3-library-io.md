---
title: "io — Core tools for working with streams"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/io.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use io — Core tools for working with streams."
relates_to:
  - by-subject/python/3/python-3-library-io-2.md
---

# io — Core tools for working with streams

> Source: https://docs.python.org/3/library/io.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use io — Core tools for working with streams.

Source code: [Lib/io.py](https://github.com/python/cpython/tree/3.15/Lib/io.py)

## Overview

The io module provides Python’s main facilities for dealing with various types of I/O. There are three main types of I/O: text I/O, binary I/O and raw I/O. These are generic categories, and various backing stores can be used for each of them. A concrete object belonging to any of these categories is called a [file object](https://docs.python.org/3/glossary.html#term-file-object). Other common terms are stream and file-like object.

Independent of its category, each concrete stream object will also have various capabilities: it can be read-only, write-only, or read-write. It can also allow arbitrary random access (seeking forwards or backwards to any location), or only sequential access (for example in the case of a socket or pipe).

All streams are careful about the type of data you give to them. For example giving a [str](https://docs.python.org/3/builtins/stdtypes.html#str) object to the write() method of a binary stream will raise a [TypeError](https://docs.python.org/3/builtins/exceptions.html#TypeError). So will giving a [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes) object to the write() method of a text stream.

Changed in version 3.3: Operations that used to raise [IOError](https://docs.python.org/3/builtins/exceptions.html#IOError) now raise [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError), since IOError is now an alias of OSError.

## Text I/O

Text I/O expects and produces [str](https://docs.python.org/3/builtins/stdtypes.html#str) objects. This means that whenever the backing store is natively made of bytes (such as in the case of a file), encoding and decoding of data is made transparently as well as optional translation of platform-specific newline characters.

The easiest way to create a text stream is with [open()](https://docs.python.org/3/builtins/functions.html#open), optionally specifying an encoding:

```
f = open("myfile.txt", "r", encoding="utf-8")

```

In-memory text streams are also available as StringIO objects:

```
f = io.StringIO("some initial text data")

```

Note

When working with a non-blocking stream, be aware that read operations on text I/O objects might raise a [BlockingIOError](https://docs.python.org/3/builtins/exceptions.html#BlockingIOError) if the stream cannot perform the operation immediately.

The text stream API is described in detail in the documentation of TextIOBase.

## Binary I/O

Binary I/O (also called buffered I/O) expects [bytes-like objects](https://docs.python.org/3/glossary.html#term-bytes-like-object) and produces [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes) objects. No encoding, decoding, or newline translation is performed. This category of streams can be used for all kinds of non-text data, and also when manual control over the handling of text data is desired.

The easiest way to create a binary stream is with [open()](https://docs.python.org/3/builtins/functions.html#open) with 'b' in the mode string:

```
f = open("myfile.jpg", "rb")

```

In-memory binary streams are also available as BytesIO objects:

```
f = io.BytesIO(b"some initial binary data: \x00\x01")

```

The binary stream API is described in detail in the docs of BufferedIOBase.

Other library modules may provide additional ways to create text or binary streams. See [socket.socket.makefile()](https://docs.python.org/3/library/socket.html#socket.socket.makefile) for example.

## Raw I/O

Raw I/O (also called unbuffered I/O) is generally used as a low-level building-block for binary and text streams; it is rarely useful to directly manipulate a raw stream from user code. Nevertheless, you can create a raw stream by opening a file in binary mode with buffering disabled:

```
f = open("myfile.jpg", "rb", buffering=0)

```

The raw stream API is described in detail in the docs of RawIOBase.

Warning

Raw I/O is a low-level interface and methods generally must have their return values checked and be explicitly retried to ensure an operation completes. For instance write() returns the number of bytes written which may be less than the number of bytes provided (a partial write). High-level I/O objects like Binary I/O and Text I/O implement retry behavior.
