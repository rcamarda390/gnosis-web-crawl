---
title: "subprocess — Subprocess management: Popen Constructor (cont. 2)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/subprocess.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use subprocess — Subprocess management: Popen Constructor (cont. 2)."
relates_to:
  - by-subject/python/3/python-3-library-subprocess.md
  - by-subject/python/3/python-3-library-subprocess-5.md
  - by-subject/python/3/python-3-library-subprocess-7.md
---

# subprocess — Subprocess management

> Source: https://docs.python.org/3/library/subprocess.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use subprocess — Subprocess management: Popen Constructor (cont. 2).

## Popen Constructor (cont. 2)

On Windows, if args is a sequence, it will be converted to a string in a manner described in Converting an argument sequence to a string on Windows. This is because the underlying CreateProcess() operates on strings.

Changed in version 3.6: args parameter accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object) if shell is False and a sequence containing path-like objects on POSIX.

Changed in version 3.8: args parameter accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object) if shell is False and a sequence containing bytes and path-like objects on Windows.

The shell argument (which defaults to False) specifies whether to use the shell as the program to execute. If shell is True, it is recommended to pass args as a string rather than as a sequence.

On POSIX with shell=True, the shell defaults to /bin/sh. If args is a string, the string specifies the command to execute through the shell. This means that the string must be formatted exactly as it would be when typed at the shell prompt. This includes, for example, quoting or backslash escaping filenames with spaces in them. If args is a sequence, the first item specifies the command string, and any additional items will be treated as additional arguments to the shell itself. That is to say, Popen does the equivalent of:

```
Popen(['/bin/sh', '-c', args[0], args[1], ...])

```

On Windows with shell=True, the COMSPEC environment variable specifies the default shell. The only time you need to specify shell=True on Windows is when the command you wish to execute is built into the shell (e.g. dir or copy). You do not need shell=True to run a batch file or console-based executable.

Note

Read the Security Considerations section before using shell=True.

## Popen Constructor (cont. 3)

bufsize will be supplied as the corresponding argument to the [open()](https://docs.python.org/3/builtins/functions.html#open) function when creating the stdin/stdout/stderr pipe file objects:
- 0 means unbuffered (read and write are one system call and can return short)
- 1 means line buffered (only usable if text=True or universal_newlines=True)
- any other positive value means use a buffer of approximately that size
- negative bufsize (the default) means the system default of io.DEFAULT_BUFFER_SIZE will be used.

Changed in version 3.3.1: bufsize now defaults to -1 to enable buffering by default to match the behavior that most code expects. In versions prior to Python 3.2.4 and 3.3.1 it incorrectly defaulted to 0 which was unbuffered and allowed short reads. This was unintentional and did not match the behavior of Python 2 as most code expected.

The executable argument specifies a replacement program to execute. It is very seldom needed. When shell=False, executable replaces the program to execute specified by args. However, the original args is still passed to the program. Most programs treat the program specified by args as the command name, which can then be different from the program actually executed. On POSIX, the args name becomes the display name for the executable in utilities such as ps. If shell=True, on POSIX the executable argument specifies a replacement shell for the default /bin/sh.

Changed in version 3.6: executable parameter accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object) on POSIX.

Changed in version 3.8: executable parameter accepts a bytes and [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object) on Windows.

Changed in version 3.12: Changed Windows shell search order for shell=True. The current directory and %PATH% are replaced with %COMSPEC% and %SystemRoot%\System32\cmd.exe. As a result, dropping a malicious program named cmd.exe into a current directory no longer works.
