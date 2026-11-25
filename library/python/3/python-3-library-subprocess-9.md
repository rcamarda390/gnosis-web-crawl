---
title: "subprocess — Subprocess management: Popen Constructor (cont. 8)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/subprocess.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use subprocess — Subprocess management: Popen Constructor (cont. 8)."
relates_to:
  - by-subject/python/3/python-3-library-subprocess.md
  - by-subject/python/3/python-3-library-subprocess-8.md
  - by-subject/python/3/python-3-library-subprocess-10.md
---

# subprocess — Subprocess management

> Source: https://docs.python.org/3/library/subprocess.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use subprocess — Subprocess management: Popen Constructor (cont. 8).

## Popen Constructor (cont. 8)

If given, creationflags, can be one or more of the following flags:
- CREATE_NEW_CONSOLE
- CREATE_NEW_PROCESS_GROUP
- ABOVE_NORMAL_PRIORITY_CLASS
- BELOW_NORMAL_PRIORITY_CLASS
- HIGH_PRIORITY_CLASS
- IDLE_PRIORITY_CLASS
- NORMAL_PRIORITY_CLASS
- REALTIME_PRIORITY_CLASS
- CREATE_NO_WINDOW
- DETACHED_PROCESS
- CREATE_DEFAULT_ERROR_MODE
- CREATE_BREAKAWAY_FROM_JOB

pipesize can be used to change the size of the pipe when PIPE is used for stdin, stdout or stderr. The size of the pipe is only changed on platforms that support this (only Linux at this time of writing). Other platforms will ignore this parameter.

Changed in version 3.10: Added the pipesize parameter.

Popen objects are supported as context managers via the [with](https://docs.python.org/3/reference/compound_stmts.html#with) statement: on exit, standard file descriptors are closed, and the process is waited for.

```
with Popen(["ifconfig"], stdout=PIPE) as proc:
    log.write(proc.stdout.read())

```

Popen and the other functions in this module that use it raise an [auditing event](by-subject/python/3/python-3-library-sys.md) subprocess.Popen with arguments executable, args, cwd, and env. The value for args may be a single string or a list of strings, depending on platform.

Changed in version 3.2: Added context manager support.

Changed in version 3.6: Popen destructor now emits a [ResourceWarning](https://docs.python.org/3/builtins/exceptions.html#ResourceWarning) warning if the child process is still running.

## Popen Constructor (cont. 9)

Changed in version 3.8: Popen can use [os.posix_spawn()](by-subject/python/3/python-3-library-os.md) in some cases for better performance. On Windows Subsystem for Linux and QEMU User Emulation, Popen constructor using os.posix_spawn() no longer raise an exception on errors like missing program, but the child process fails with a non-zero returncode.

## Exceptions

Exceptions raised in the child process, before the new program has started to execute, will be re-raised in the parent.

The most common exception raised is [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError). This occurs, for example, when trying to execute a non-existent file. Applications should prepare for OSError exceptions. Note that, when shell=True, OSError will be raised by the child only if the selected shell itself was not found. To determine if the shell failed to find the requested application, it is necessary to check the return code or output from the subprocess.

A [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) will be raised if Popen is called with invalid arguments.

check_call() and check_output() will raise CalledProcessError if the called process returns a non-zero return code.

All of the functions and methods that accept a timeout parameter, such as run() and Popen.communicate() will raise TimeoutExpired if the timeout expires before the process exits.

Exceptions defined in this module all inherit from SubprocessError.

Added in version 3.3: The SubprocessError base class was added.
