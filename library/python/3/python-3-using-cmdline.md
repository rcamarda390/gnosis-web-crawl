---
title: "1. Command line and environment"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/using/cmdline.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use 1. Command line and environment."
relates_to:
  - by-subject/python/3/python-3-using-cmdline-2.md
---

# 1. Command line and environment

> Source: https://docs.python.org/3/using/cmdline.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 1. Command line and environment.

The CPython interpreter scans the command line and the environment for various settings.

CPython implementation detail: Other implementations’ command line schemes may differ. See [Alternate Implementations](https://docs.python.org/3/reference/introduction.html#implementations) for further resources.

## 1.1. Command line

When invoking Python, you may specify any of these options:

```
python [-bBdEhiIOPqRsSuvVWx?] [-c command | -m module-name | script | - ] [args]

```

The most common use case is, of course, a simple invocation of a script:

```
python myscript.py

```

## 1.1.1. Interface options

The interpreter interface resembles that of the UNIX shell, but provides some additional methods of invocation:
- When called with standard input connected to a tty device, it prompts for commands and executes them until an EOF (an end-of-file character, you can produce that with Ctrl-D on UNIX or Ctrl-Z, Enter on Windows) is read. For more on interactive mode, see [Interactive Mode](https://docs.python.org/3/tutorial/appendix.html#tut-interac).
- When called with a file name argument or with a file as standard input, it reads and executes a script from that file.
- When called with a directory name argument, it reads and executes an appropriately named script from that directory.
- When called with -c command, it executes the Python statement(s) given as command. Here command may contain multiple statements separated by newlines.
- When called with -m module-name, the given module is located using the standard import mechanism and executed as a script.

In non-interactive mode, the entire input is parsed before it is executed.

An interface option terminates the list of options consumed by the interpreter, all consecutive arguments will end up in [sys.argv](by-subject/python/3/python-3-library-sys.md) – note that the first element, subscript zero (sys.argv[0]), is a string reflecting the program’s source.   -c <command>

Execute the Python code in command. command can be one or more statements separated by newlines, with significant leading whitespace as in normal module code.

If this option is given, the first element of [sys.argv](by-subject/python/3/python-3-library-sys.md) will be "-c" and the current directory will be added to the start of [sys.path](by-subject/python/3/python-3-library-sys.md) (allowing modules in that directory to be imported as top level modules).

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) cpython.run_command with argument command.

Changed in version 3.14: command is automatically dedented before execution.     -m <module-name>
