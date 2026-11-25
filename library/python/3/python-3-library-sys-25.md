---
title: "sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 49)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sys.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 49)."
relates_to:
  - by-subject/python/3/python-3-library-sys.md
  - by-subject/python/3/python-3-library-sys-24.md
---

# sys — System-specific parameters and functions

> Source: https://docs.python.org/3/library/sys.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 49).

## sys — System-specific parameters and functions (continued 49)

The version number used to form registry keys on Windows platforms. This is stored as string resource 1000 in the Python DLL. The value is normally the major and minor versions of the running Python interpreter. It is provided in the sys module for informational purposes; modifying this value has no effect on the registry keys used by Python.

[Availability](https://docs.python.org/3/library/intro.html#availability): Windows.     sys.monitoring

Namespace containing functions and constants for register callbacks and controlling monitoring events. See [sys.monitoring](https://docs.python.org/3/library/sys.monitoring.html#module-sys.monitoring) for details.    sys._xoptions

A dictionary of the various implementation-specific flags passed through the [-X](by-subject/python/3/python-3-using-cmdline.md) command-line option. Option names are either mapped to their values, if given explicitly, or to [True](https://docs.python.org/3/builtins/constants.html#True). Example:

```
$ ./python -Xa=b -Xc
Python 3.2a3+ (py3k, Oct 16 2010, 20:14:50)
[GCC 4.4.3] on linux2
Type "help", "copyright", "credits" or "license" for more information.
>>> import sys
>>> sys._xoptions
{'a': 'b', 'c': True}

```

CPython implementation detail: This is a CPython-specific way of accessing options passed through [-X](by-subject/python/3/python-3-using-cmdline.md). Other implementations may export them through other means, or not at all.

Added in version 3.2.

Citations

  [C99]

ISO/IEC 9899:1999. “Programming languages – C.” A public draft of this standard is available at [https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1256.pdf](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1256.pdf).
