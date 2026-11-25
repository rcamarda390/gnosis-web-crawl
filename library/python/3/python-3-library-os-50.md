---
title: "os — Miscellaneous operating system interfaces: Process Management (cont. 7)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Process Management (cont. 7)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-49.md
  - by-subject/python/3/python-3-library-os-51.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Process Management (cont. 7).

## Process Management (cont. 7)

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.     os.pidfd_open(pid, flags=0)

Return a file descriptor referring to the process pid with flags set. This descriptor can be used to perform process management without races and signals.

See the [pidfd_open(2)](https://manpages.debian.org/pidfd_open(2)) man page for more details.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 5.3, Android >= [build-time](by-subject/python/3/python-3-library-sys.md) API level 31

Added in version 3.9.    os.PIDFD_NONBLOCK

This flag indicates that the file descriptor will be non-blocking. If the process referred to by the file descriptor has not yet terminated, then an attempt to wait on the file descriptor using [waitid(2)](https://manpages.debian.org/waitid(2)) will immediately return the error [EAGAIN](https://docs.python.org/3/library/errno.html#errno.EAGAIN) rather than blocking.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 5.10

Added in version 3.12.     os.plock(op, /)

Lock program segments into memory. The value of op (defined in <sys/lock.h>) determines which segments are locked.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI, not macOS, not iOS.     os.popen(cmd, mode='r', buffering=-1)

Open a pipe to or from command cmd. The return value is an open file object connected to the pipe, which can be read or written depending on whether mode is 'r' (default) or 'w'. The buffering argument have the same meaning as the corresponding argument to the built-in [open()](https://docs.python.org/3/builtins/functions.html#open) function. The returned file object reads or writes text strings rather than bytes.

## Process Management (cont. 8)

The close method returns [None](https://docs.python.org/3/builtins/constants.html#None) if the subprocess exited successfully, or the subprocess’s return code if there was an error. On POSIX systems, if the return code is positive it represents the return value of the process left-shifted by one byte. If the return code is negative, the process was terminated by the signal given by the negated value of the return code. (For example, the return value might be - signal.SIGKILL if the subprocess was killed.) On Windows systems, the return value contains the signed integer return code from the child process.

On Unix, waitstatus_to_exitcode() can be used to convert the close method result (exit status) into an exit code if it is not None. On Windows, the close method result is directly the exit code (or None).

This is implemented using [subprocess.Popen](by-subject/python/3/python-3-library-subprocess.md); see that class’s documentation for more powerful ways to manage and communicate with subprocesses.

[Availability](https://docs.python.org/3/library/intro.html#availability): not WASI, not Android, not iOS.

Note

The Python UTF-8 Mode affects encodings used for cmd and pipe contents.

popen() is a simple wrapper around [subprocess.Popen](by-subject/python/3/python-3-library-subprocess.md). Use subprocess.Popen or [subprocess.run()](by-subject/python/3/python-3-library-subprocess.md) to control options like encodings.

[Soft deprecated](https://docs.python.org/3/glossary.html#term-soft-deprecated) since version 3.14: The [subprocess](by-subject/python/3/python-3-library-subprocess.md) module is recommended instead.     os.posix_spawn(path, argv, env, *, file_actions=None, setpgroup=None, resetids=False, setsid=False, setsigmask=(), setsigdef=(), scheduler=None)

Wraps the posix_spawn() C library API for use from Python.

Most users should use [subprocess.run()](by-subject/python/3/python-3-library-subprocess.md) instead of posix_spawn().
