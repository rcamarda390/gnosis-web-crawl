---
title: "os — Miscellaneous operating system interfaces: File Descriptor Operations (cont. 14)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: File Descriptor Operations (cont. 14)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-16.md
  - by-subject/python/3/python-3-library-os-18.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: File Descriptor Operations (cont. 14).

## File Descriptor Operations (cont. 14)

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.

Added in version 3.3.     os.SF_NOCACHE

Parameter to the sendfile() function, if the implementation supports it. The data won’t be cached in the virtual memory and will be freed afterwards.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.

Added in version 3.11.     os.set_blocking(fd, blocking, /)

Set the blocking mode of the specified file descriptor. Set the O_NONBLOCK flag if blocking is False, clear the flag otherwise.

See also get_blocking() and [socket.socket.setblocking()](https://docs.python.org/3/library/socket.html#socket.socket.setblocking).

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, Windows.

The function is limited on WASI, see [WebAssembly platforms](https://docs.python.org/3/library/intro.html#wasm-availability) for more information.

On Windows, this function is limited to pipes.

Added in version 3.5.

Changed in version 3.12: Added support for pipes on Windows.     os.splice(src, dst, count, offset_src=None, offset_dst=None, flags=0)

Transfer count bytes from file descriptor src, starting from offset offset_src, to file descriptor dst, starting from offset offset_dst.

The splicing behaviour can be modified by specifying a flags value. Any of the following variables may used, combined using bitwise OR (the | operator):
- If SPLICE_F_MOVE is specified, the kernel is asked to move pages instead of copying, but pages may still be copied if the kernel cannot move the pages from the pipe.
- If SPLICE_F_NONBLOCK is specified, the kernel is asked to not block on I/O. This makes the splice pipe operations nonblocking, but splice may nevertheless block because the spliced file descriptors may block.
- If SPLICE_F_MORE is specified, it hints to the kernel that more data will be coming in a subsequent splice.

## File Descriptor Operations (cont. 15)

At least one of the file descriptors must refer to a pipe. If offset_src is None, then src is read from the current position; respectively for offset_dst. The offset associated to the file descriptor that refers to a pipe must be None. The files pointed to by src and dst must reside in the same filesystem, otherwise an [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) is raised with [errno](https://docs.python.org/3/builtins/exceptions.html#OSError.errno) set to [errno.EXDEV](https://docs.python.org/3/library/errno.html#errno.EXDEV).

This copy is done without the additional cost of transferring data from the kernel to user space and then back into the kernel. Additionally, some filesystems could implement extra optimizations. The copy is done as if both files are opened as binary.

Upon successful completion, returns the number of bytes spliced to or from the pipe. A return value of 0 means end of input. If src refers to a pipe, then this means that there was no data to transfer, and it would not make sense to block because there are no writers connected to the write end of the pipe.

See also

The [splice(2)](https://manpages.debian.org/splice(2)) man page.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 2.6.17 with glibc >= 2.5

Added in version 3.10.     os.SPLICE_F_MOVE  os.SPLICE_F_NONBLOCK  os.SPLICE_F_MORE

Added in version 3.10.     os.readv(fd, buffers, /)

Read from a file descriptor fd into a number of mutable [bytes-like objects](https://docs.python.org/3/glossary.html#term-bytes-like-object) buffers. Transfer data into each buffer until it is full and then move on to the next buffer in the sequence to hold the rest of the data.

Return the total number of bytes actually read which can be less than the total capacity of all the objects.

The operating system may set a limit (sysconf() value 'SC_IOV_MAX') on the number of buffers that can be used.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix.

Added in version 3.3.     os.tcgetpgrp(fd, /)
