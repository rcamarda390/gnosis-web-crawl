---
title: "1. Command line and environment: 1.2. Environment variables (cont. 2)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/using/cmdline.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use 1. Command line and environment: 1.2. Environment variables (cont. 2)."
relates_to:
  - by-subject/python/3/python-3-using-cmdline.md
  - by-subject/python/3/python-3-using-cmdline-9.md
  - by-subject/python/3/python-3-using-cmdline-11.md
---

# 1. Command line and environment

> Source: https://docs.python.org/3/using/cmdline.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 1. Command line and environment: 1.2. Environment variables (cont. 2).

## 1.2. Environment variables (cont. 2)

If this is set to a non-empty string it is equivalent to specifying the -i option.

This variable can also be modified by Python code using [os.environ](by-subject/python/3/python-3-library-os.md) to force inspect mode on program termination.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) cpython.run_stdin with no arguments.

Changed in version 3.12.5: (also 3.11.10, 3.10.15, 3.9.20, and 3.8.20) Emits audit events.

Changed in version 3.13: Uses PyREPL if possible, in which case PYTHONSTARTUP is also executed. Emits audit events.     PYTHONUNBUFFERED

If this is set to a non-empty string it is equivalent to specifying the -u option.    PYTHONVERBOSE

If this is set to a non-empty string it is equivalent to specifying the -v option. If set to an integer, it is equivalent to specifying -v multiple times.    PYTHONCASEOK

If this is set, Python ignores case in [import](https://docs.python.org/3/reference/simple_stmts.html#import) statements. This only works on Windows and macOS.    PYTHONDONTWRITEBYTECODE

If this is set to a non-empty string, Python won’t try to write .pyc files on the import of source modules. This is equivalent to specifying the -B option.    PYTHONPYCACHEPREFIX

If this is set, Python will write .pyc files in a mirror directory tree at this path, instead of in __pycache__ directories within the source tree. This is equivalent to specifying the -X pycache_prefix=PATH option.

Added in version 3.8.     PYTHONHASHSEED

If this variable is not set or set to random, a random value is used to seed the hashes of str and bytes objects.

If PYTHONHASHSEED is set to an integer value, it is used as a fixed seed for generating the hash() of the types covered by the hash randomization.

Its purpose is to allow repeatable hashing, such as for selftests for the interpreter itself, or to allow a cluster of python processes to share hash values.

## 1.2. Environment variables (cont. 3)

The integer must be a decimal number in the range [0,4294967295]. Specifying the value 0 will disable hash randomization.

Added in version 3.2.3.     PYTHONINTMAXSTRDIGITS

If this variable is set to an integer, it is used to configure the interpreter’s global [integer string conversion length limitation](https://docs.python.org/3/builtins/stdtypes.html#int-max-str-digits).

Added in version 3.11.     PYTHONIOENCODING

If this is set before running the interpreter, it overrides the encoding used for stdin/stdout/stderr, in the syntax encodingname:errorhandler. Both the encodingname and the :errorhandler parts are optional and have the same meaning as in [str.encode()](https://docs.python.org/3/builtins/stdtypes.html#str.encode).

For stderr, the :errorhandler part is ignored; the handler will always be 'backslashreplace'.

Changed in version 3.4: The encodingname part is now optional.

Changed in version 3.6: On Windows, the encoding specified by this variable is ignored for interactive console buffers unless PYTHONLEGACYWINDOWSSTDIO is also specified. Files and pipes redirected through the standard streams are not affected.     PYTHONNOUSERSITE

This is equivalent to the -s option. If this is set, Python won’t add the [user site-packages directory](https://docs.python.org/3/library/site.html#site.USER_SITE) to [sys.path](by-subject/python/3/python-3-library-sys.md).

See also

[PEP 370](https://peps.python.org/pep-0370/) – Per user site-packages directory     PYTHONUSERBASE

Defines the [user base directory](https://docs.python.org/3/library/site.html#site.USER_BASE), which is used to compute the path of the [user site-packages directory](https://docs.python.org/3/library/site.html#site.USER_SITE) and [installation paths](https://docs.python.org/3/library/sysconfig.html#sysconfig-user-scheme) for python -m pip install --user.

To disable the user site-packages, see PYTHONNOUSERSITE or the -s option.

See also

[PEP 370](https://peps.python.org/pep-0370/) – Per user site-packages directory     PYTHONEXECUTABLE
