---
title: "os — Miscellaneous operating system interfaces: Process Management (cont. 5)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Process Management (cont. 5)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-48.md
  - by-subject/python/3/python-3-library-os-50.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Process Management (cont. 5).

## Process Management (cont. 5)

Changed in version 3.8: Calling fork() in a subinterpreter is no longer supported ([RuntimeError](https://docs.python.org/3/builtins/exceptions.html#RuntimeError) is raised).

Changed in version 3.12: If Python is able to detect that your process has multiple threads, os.fork() now raises a [DeprecationWarning](https://docs.python.org/3/builtins/exceptions.html#DeprecationWarning).

We chose to surface this as a warning, when detectable, to better inform developers of a design problem that the POSIX platform specifically notes as not supported. Even in code that appears to work, it has never been safe to mix threading with os.fork() on POSIX platforms. The CPython runtime itself has always made API calls that are not safe for use in the child process when threads existed in the parent (such as malloc and free).

Users of macOS or users of libc or malloc implementations other than those typically found in glibc to date are among those already more likely to experience deadlocks running such code.

See [this discussion on fork being incompatible with threads](https://discuss.python.org/t/33555) for technical details of why we’re surfacing this longstanding platform compatibility problem to developers.

[Availability](https://docs.python.org/3/library/intro.html#availability): POSIX, not WASI, not Android, not iOS.     os.forkpty()

Fork a child process, using a new pseudo-terminal as the child’s controlling terminal. Return a pair of (pid, fd), where pid is 0 in the child, the new child’s process id in the parent, and fd is the file descriptor of the master end of the pseudo-terminal. For a more portable approach, use the [pty](https://docs.python.org/3/library/pty.html#module-pty) module. If an error occurs [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) is raised.

The returned file descriptor fd is non-inheritable.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.forkpty with no arguments.

Warning

## Process Management (cont. 6)

On macOS the use of this function is unsafe when mixed with using higher-level system APIs, and that includes using [urllib.request](by-subject/python/3/python-3-library-urllib-request.md).

Changed in version 3.8: Calling forkpty() in a subinterpreter is no longer supported ([RuntimeError](https://docs.python.org/3/builtins/exceptions.html#RuntimeError) is raised).

Changed in version 3.12: If Python is able to detect that your process has multiple threads, this now raises a [DeprecationWarning](https://docs.python.org/3/builtins/exceptions.html#DeprecationWarning). See the longer explanation on os.fork().

Changed in version 3.15: The returned file descriptor is now made non-inheritable.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI, not Android, not iOS.     os.kill(pid, sig, /)

Send signal sig to the process pid. Constants for the specific signals available on the host platform are defined in the [signal](https://docs.python.org/3/library/signal.html#module-signal) module.

Windows: The [signal.CTRL_C_EVENT](https://docs.python.org/3/library/signal.html#signal.CTRL_C_EVENT) and [signal.CTRL_BREAK_EVENT](https://docs.python.org/3/library/signal.html#signal.CTRL_BREAK_EVENT) signals are special signals which can only be sent to console processes which share a common console window, e.g., some subprocesses. Any other value for sig will cause the process to be unconditionally killed by the TerminateProcess API, and the exit code will be set to sig.

See also [signal.pthread_kill()](https://docs.python.org/3/library/signal.html#signal.pthread_kill).

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.kill with arguments pid, sig.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, Windows, not WASI, not iOS.

Changed in version 3.2: Added Windows support.     os.killpg(pgid, sig, /)

Send the signal sig to the process group pgid.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.killpg with arguments pgid, sig.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI, not iOS.     os.nice(increment, /)

Add increment to the process’s “niceness”. Return the new niceness.
