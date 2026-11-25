---
title: "io — Core tools for working with streams: I/O base classes   class io.IOBase (cont. 4)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/io.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use io — Core tools for working with streams: I/O base classes   class io.IOBase (cont. 4)."
relates_to:
  - by-subject/python/3/python-3-library-io.md
  - by-subject/python/3/python-3-library-io-5.md
  - by-subject/python/3/python-3-library-io-7.md
---

# io — Core tools for working with streams

> Source: https://docs.python.org/3/library/io.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use io — Core tools for working with streams: I/O base classes   class io.IOBase (cont. 4).

## I/O base classes   class io.IOBase (cont. 4)

If 0 is returned and len(b) is not 0, this indicates end of file. If the object is in non-blocking mode and no bytes are available, None is returned.    write(b, /)

Write the given [bytes-like object](https://docs.python.org/3/glossary.html#term-bytes-like-object), b, to the underlying raw stream, and return the number of bytes written. This can be less than the length of b in bytes, depending on specifics of the underlying raw stream, and especially if it is in non-blocking mode. None is returned if the raw stream is set not to block and no single byte could be readily written to it. The caller may release or mutate b after this method returns, so the implementation should only access b during the method call.

Warning

This function does not ensure all bytes are written or an exception is thrown. Callers may implement that behavior by checking the return value and, if it is less than the length of b, looping with additional write calls until all unwritten bytes are written. High-level I/O objects like Binary I/O and Text I/O implement retry behavior.

## Raw file I/O   class io.FileIO(name, mode='r', closefd=True, opener=None)

A raw binary stream representing an OS-level file containing bytes data. It inherits from RawIOBase and implements its low-level access design. This means write() does not guarantee all bytes are written and read() may read less bytes than requested even when more bytes may be present in the underlying file. To get “write all” and “read at least” behavior, use Binary I/O.

The name can be one of two things:
- a character string or [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes) object representing the path to the file which will be opened. In this case closefd must be True (the default) otherwise an error will be raised.
- an integer representing the number of an existing OS-level file descriptor to which the resulting FileIO object will give access. When the FileIO object is closed this fd will be closed as well, unless closefd is set to False.

The mode can be 'r', 'w', 'x' or 'a' for reading (default), writing, exclusive creation or appending. The file will be created if it doesn’t exist when opened for writing or appending; it will be truncated when opened for writing. [FileExistsError](https://docs.python.org/3/builtins/exceptions.html#FileExistsError) will be raised if it already exists when opened for creating. Opening a file for creating implies writing, so this mode behaves in a similar way to 'w'. Add a '+' to the mode to allow simultaneous reading and writing.

A custom opener can be used by passing a callable as opener. The underlying file descriptor for the file object is then obtained by calling opener with (name, flags). opener must return an open file descriptor (passing [os.open](by-subject/python/3/python-3-library-os.md) as opener results in functionality similar to passing None).

The newly created file is [non-inheritable](by-subject/python/3/python-3-library-os.md).

See the [open()](https://docs.python.org/3/builtins/functions.html#open) built-in function for examples on using the opener parameter.

Warning

## Raw file I/O   class io.FileIO(name, mode='r', closefd=True, opener=None) (cont. 1)

FileIO is a low-level I/O object and members, such as read() and write(), need to have their return values checked explicitly in a retry loop to implement “write all” and “read at least” behavior. High-level I/O objects Binary I/O and Text I/O implement retry behavior.

Changed in version 3.3: The opener parameter was added. The 'x' mode was added.

Changed in version 3.4: The file is now non-inheritable.

FileIO provides these data attributes in addition to those from RawIOBase and IOBase:   mode

The mode as given in the constructor.    name

The file name. This is the file descriptor of the file when no name is given in the constructor.
