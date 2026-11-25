---
title: "sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 43)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sys.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 43)."
relates_to:
  - by-subject/python/3/python-3-library-sys.md
  - by-subject/python/3/python-3-library-sys-21.md
  - by-subject/python/3/python-3-library-sys-23.md
---

# sys — System-specific parameters and functions

> Source: https://docs.python.org/3/library/sys.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 43).

## sys — System-specific parameters and functions (continued 43)

When the code is executed in the remote process, an auditing event sys.remote_exec is raised with the pid and the path to the script file. This event is raised in the process that called sys.remote_exec().

When the script is executed in the remote process, an auditing event cpython.remote_debugger_script is raised with the path in the remote process. This event is raised in the remote process, not the one that called sys.remote_exec().

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, Windows.

Added in version 3.14: See [PEP 768](https://peps.python.org/pep-0768/) for more details.     sys._enablelegacywindowsfsencoding()

Changes the [filesystem encoding and error handler](https://docs.python.org/3/glossary.html#term-filesystem-encoding-and-error-handler) to ‘mbcs’ and ‘replace’ respectively, for consistency with versions of Python prior to 3.6.

This is equivalent to defining the [PYTHONLEGACYWINDOWSFSENCODING](by-subject/python/3/python-3-using-cmdline.md) environment variable before launching Python.

See also sys.getfilesystemencoding() and sys.getfilesystemencodeerrors().

[Availability](https://docs.python.org/3/library/intro.html#availability): Windows.

Note

Changing the filesystem encoding after Python startup is risky because the old fsencoding or paths encoded by the old fsencoding may be cached somewhere. Use [PYTHONLEGACYWINDOWSFSENCODING](by-subject/python/3/python-3-using-cmdline.md) instead.

Added in version 3.6: See [PEP 529](https://peps.python.org/pep-0529/) for more details.

Deprecated since version 3.13, will be removed in version 3.16: Use [PYTHONLEGACYWINDOWSFSENCODING](by-subject/python/3/python-3-using-cmdline.md) instead.     sys.stdin  sys.stdout  sys.stderr

## sys — System-specific parameters and functions (continued 44)

[File objects](https://docs.python.org/3/glossary.html#term-file-object) used by the interpreter for standard input, output and errors:
- stdin is used for all interactive input (including calls to [input()](https://docs.python.org/3/builtins/functions.html#input));
- stdout is used for the output of [print()](https://docs.python.org/3/builtins/functions.html#print) and [expression](https://docs.python.org/3/glossary.html#term-expression) statements and for the prompts of [input()](https://docs.python.org/3/builtins/functions.html#input);
- The interpreter’s own prompts and its error messages go to stderr.

These streams are regular [text files](https://docs.python.org/3/glossary.html#term-text-file) like those returned by the [open()](https://docs.python.org/3/builtins/functions.html#open) function. Their parameters are chosen as follows:
- The encoding and error handling are initialized from [PyConfig.stdio_encoding](https://docs.python.org/3/c-api/init_config.html#c.PyConfig.stdio_encoding) and [PyConfig.stdio_errors](https://docs.python.org/3/c-api/init_config.html#c.PyConfig.stdio_errors).

On Windows, UTF-8 is used for the console device. Non-character devices such as disk files and pipes use the system locale encoding (i.e. the ANSI codepage). Non-console character devices such as NUL (i.e. where isatty() returns True) use the value of the console input and output codepages at startup, respectively for stdin and stdout/stderr. This defaults to the system [locale encoding](https://docs.python.org/3/glossary.html#term-locale-encoding) if the process is not initially attached to a console.

The special behaviour of the console can be overridden by setting the environment variable PYTHONLEGACYWINDOWSSTDIO before starting Python. In that case, the console codepages are used as for any other character device.
