---
title: "os — Miscellaneous operating system interfaces: Process Management (cont. 11)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Process Management (cont. 11)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-51.md
  - by-subject/python/3/python-3-library-os-53.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Process Management (cont. 11).

## Process Management (cont. 11)

Wraps the posix_spawnp() C library API for use from Python.

Similar to posix_spawn() except that the system searches for the executable file in the list of directories specified by the PATH environment variable (in the same way as for execvp(3)).

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.posix_spawn with arguments path, argv, env.

Added in version 3.8.

[Availability](https://docs.python.org/3/library/intro.html#availability): POSIX, not WASI, not Android, not iOS.

See posix_spawn() documentation.     os.register_at_fork(*, before=None, after_in_parent=None, after_in_child=None)

Register callables to be executed when a new child process is forked using os.fork() or similar process cloning APIs. The parameters are optional and keyword-only. Each specifies a different call point.
- before is a function called before forking a child process.
- after_in_parent is a function called from the parent process after forking a child process.
- after_in_child is a function called from the child process.

These calls are only made if control is expected to return to the Python interpreter. A typical [subprocess](by-subject/python/3/python-3-library-subprocess.md) launch will not trigger them as the child is not going to re-enter the interpreter.

Functions registered for execution before forking are called in reverse registration order. Functions registered for execution after forking (either in the parent or in the child) are called in registration order.

Note that fork() calls made by third-party C code may not call those functions, unless it explicitly calls [PyOS_BeforeFork()](https://docs.python.org/3/c-api/sys.html#c.PyOS_BeforeFork), [PyOS_AfterFork_Parent()](https://docs.python.org/3/c-api/sys.html#c.PyOS_AfterFork_Parent) and [PyOS_AfterFork_Child()](https://docs.python.org/3/c-api/sys.html#c.PyOS_AfterFork_Child).

There is no way to unregister a function.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI, not Android, not iOS.

## Process Management (cont. 12)

Added in version 3.7.     os.spawnl(mode, file, ...)  os.spawnle(mode, file, ..., env)  os.spawnlp(mode, file, ...)  os.spawnlpe(mode, file, ..., env)  os.spawnv(mode, file, args)  os.spawnve(mode, file, args, env)  os.spawnvp(mode, file, args)  os.spawnvpe(mode, file, args, env)

Execute the program file in a new process.

(Note that the [subprocess](by-subject/python/3/python-3-library-subprocess.md) module provides more powerful facilities for spawning new processes and retrieving their results; using that module is preferable to using these functions. Check especially the [Replacing Older Functions with the subprocess Module](by-subject/python/3/python-3-library-subprocess.md) section.)

If mode is P_NOWAIT, this function returns the process id of the new process; if mode is P_WAIT, returns the process’s exit code if it exits normally, or -signal, where signal is the signal that killed the process. On Windows, the process id will actually be the process handle, so can be used with the waitpid() function.

Note on VxWorks, this function doesn’t return -signal when the new process is killed. Instead it raises OSError exception.

The “l” and “v” variants of the spawn* functions differ in how command-line arguments are passed. The “l” variants are perhaps the easiest to work with if the number of parameters is fixed when the code is written; the individual parameters simply become additional parameters to the spawnl*() functions. The “v” variants are good when the number of parameters is variable, with the arguments being passed in a list or tuple as the args parameter. In either case, the arguments to the child process must start with the name of the command being run.
