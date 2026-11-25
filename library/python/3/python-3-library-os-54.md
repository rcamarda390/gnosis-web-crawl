---
title: "os — Miscellaneous operating system interfaces: Process Management (cont. 15)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Process Management (cont. 15)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-53.md
  - by-subject/python/3/python-3-library-os-55.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Process Management (cont. 15).

## Process Management (cont. 15)

When launching an application, specify arguments to be passed as a single string. This argument may have no effect when using this function to launch a document.

The default working directory is inherited, but may be overridden by the cwd argument. This should be an absolute path. A relative path will be resolved against this argument.

Use show_cmd to override the default window style. Whether this has any effect will depend on the application being launched. Values are integers as supported by the Win32 ShellExecute() function.

startfile() returns as soon as the associated application is launched. There is no option to wait for the application to close, and no way to retrieve the application’s exit status. The path parameter is relative to the current directory or cwd. If you want to use an absolute path, make sure the first character is not a slash ('/') Use [pathlib](by-subject/python/3/python-3-library-pathlib.md) or the [os.path.normpath()](https://docs.python.org/3/library/os.path.html#os.path.normpath) function to ensure that paths are properly encoded for Win32.

To reduce interpreter startup overhead, the Win32 ShellExecute() function is not resolved until this function is first called. If the function cannot be resolved, [NotImplementedError](https://docs.python.org/3/builtins/exceptions.html#NotImplementedError) will be raised.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.startfile with arguments path, operation.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.startfile/2 with arguments path, operation, arguments, cwd, show_cmd.

[Availability](https://docs.python.org/3/library/intro.html#availability): Windows.

Changed in version 3.10: Added the arguments, cwd and show_cmd arguments, and the os.startfile/2 audit event.     os.system(command)

## Process Management (cont. 16)

Execute the command (a string) in a subshell. This is implemented by calling the Standard C function system(), and has the same limitations. Changes to [sys.stdin](by-subject/python/3/python-3-library-sys.md), etc. are not reflected in the environment of the executed command. If command generates any output, it will be sent to the interpreter standard output stream. The C standard does not specify the meaning of the return value of the C function, so the return value of the Python function is system-dependent.

On Unix, the return value is the exit status of the process encoded in the format specified for wait().

On Windows, the return value is that returned by the system shell after running command. The shell is given by the Windows environment variable COMSPEC: it is usually cmd.exe, which returns the exit status of the command run; on systems using a non-native shell, consult your shell documentation.

The [subprocess](by-subject/python/3/python-3-library-subprocess.md) module provides more powerful facilities for spawning new processes and retrieving their results; using that module is recommended to using this function. See the [Replacing Older Functions with the subprocess Module](by-subject/python/3/python-3-library-subprocess.md) section in the subprocess documentation for some helpful recipes.

On Unix, waitstatus_to_exitcode() can be used to convert the result (exit status) into an exit code. On Windows, the result is directly the exit code.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.system with argument command.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, Windows, not WASI, not Android, not iOS.     os.times()

Returns the current global process times. The return value is an object with five attributes:
- user - user time
- system - system time
- children_user - user time of all child processes
- children_system - system time of all child processes
- elapsed - elapsed real time since a fixed point in the past
