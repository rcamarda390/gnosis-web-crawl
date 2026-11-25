---
title: "os — Miscellaneous operating system interfaces: Process Management (cont. 3)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Process Management (cont. 3)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-47.md
  - by-subject/python/3/python-3-library-os-49.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Process Management (cont. 3).

## Process Management (cont. 3)

The following exit codes are defined and can be used with _exit(), although they are not required. These are typically used for system programs written in Python, such as a mail server’s external command delivery program.

Note

Some of these may not be available on all Unix platforms, since there is some variation. These constants are defined where they are defined by the underlying platform.    os.EX_OK

Exit code that means no error occurred. May be taken from the defined value of EXIT_SUCCESS on some platforms. Generally has a value of zero.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, Windows.     os.EX_USAGE

Exit code that means the command was used incorrectly, such as when the wrong number of arguments are given.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.     os.EX_DATAERR

Exit code that means the input data was incorrect.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.     os.EX_NOINPUT

Exit code that means an input file did not exist or was not readable.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.     os.EX_NOUSER

Exit code that means a specified user did not exist.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.     os.EX_NOHOST

Exit code that means a specified host did not exist.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.     os.EX_UNAVAILABLE

Exit code that means that a required service is unavailable.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.     os.EX_SOFTWARE

Exit code that means an internal software error was detected.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.     os.EX_OSERR

Exit code that means an operating system error was detected, such as the inability to fork or create a pipe.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.     os.EX_OSFILE

Exit code that means some system file did not exist, could not be opened, or had some other kind of error.

## Process Management (cont. 4)

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.     os.EX_CANTCREAT

Exit code that means a user specified output file could not be created.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.     os.EX_IOERR

Exit code that means that an error occurred while doing I/O on some file.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.     os.EX_TEMPFAIL

Exit code that means a temporary failure occurred. This indicates something that may not really be an error, such as a network connection that couldn’t be made during a retryable operation.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.     os.EX_PROTOCOL

Exit code that means that a protocol exchange was illegal, invalid, or not understood.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.     os.EX_NOPERM

Exit code that means that there were insufficient permissions to perform the operation (but not intended for file system problems).

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.     os.EX_CONFIG

Exit code that means that some kind of configuration error occurred.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.     os.EX_NOTFOUND

Exit code that means something like “an entry was not found”.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.     os.fork()

Fork a child process. Return 0 in the child and the child’s process id in the parent. If an error occurs [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) is raised.

Note that some platforms including FreeBSD <= 6.3 and Cygwin have known issues when using fork() from a thread.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.fork with no arguments.

Warning

If you use TLS sockets in an application calling fork(), see the warning in the [ssl](https://docs.python.org/3/library/ssl.html#module-ssl) documentation.

Warning

On macOS the use of this function is unsafe when mixed with using higher-level system APIs, and that includes using [urllib.request](by-subject/python/3/python-3-library-urllib-request.md).
