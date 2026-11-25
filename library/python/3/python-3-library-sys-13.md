---
title: "sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 25)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sys.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 25)."
relates_to:
  - by-subject/python/3/python-3-library-sys.md
  - by-subject/python/3/python-3-library-sys-12.md
  - by-subject/python/3/python-3-library-sys-14.md
---

# sys — System-specific parameters and functions

> Source: https://docs.python.org/3/library/sys.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 25).

## sys — System-specific parameters and functions (continued 25)

Changed in version 3.4: Added algorithm, hash_bits, seed_bits, and cutoff.     sys.hexversion

The version number encoded as a single integer. This is guaranteed to increase with each version, including proper support for non-production releases. For example, to test that the Python interpreter is at least version 1.5.2, use:

```
if sys.hexversion >= 0x010502F0:
    # use some advanced feature
    ...
else:
    # use an alternative implementation or warn the user
    ...

```

This is called hexversion since it only really looks meaningful when viewed as the result of passing it to the built-in [hex()](https://docs.python.org/3/builtins/functions.html#hex) function. The [named tuple](https://docs.python.org/3/glossary.html#term-named-tuple) sys.version_info may be used for a more human-friendly encoding of the same information.

More details of hexversion can be found at [API and ABI Versioning](https://docs.python.org/3/c-api/apiabiversion.html#apiabiversion).    sys.implementation

An object containing information about the implementation of the currently running Python interpreter. The following attributes are required to exist in all Python implementations.

name is the implementation’s identifier, e.g. 'cpython'. The actual string is defined by the Python implementation, but it is guaranteed to be lower case.

version is a named tuple, in the same format as sys.version_info. It represents the version of the Python implementation. This has a distinct meaning from the specific version of the Python language to which the currently running interpreter conforms, which sys.version_info represents. For example, for PyPy 1.8 sys.implementation.version might be sys.version_info(1, 8, 0, 'final', 0), whereas sys.version_info would be sys.version_info(2, 7, 2, 'final', 0). For CPython they are the same value, since it is the reference implementation.

hexversion is the implementation version in hexadecimal format, like sys.hexversion.

## sys — System-specific parameters and functions (continued 26)

cache_tag is the tag used by the import machinery in the filenames of cached modules. By convention, it would be a composite of the implementation’s name and version, like 'cpython-33'. However, a Python implementation may use some other value if appropriate. If cache_tag is set to None, it indicates that module caching should be disabled.

supports_isolated_interpreters is a boolean value, whether this implementation supports multiple isolated interpreters. It is True for CPython on most platforms. Platforms with this support implement the low-level _interpreters module.

See also

[PEP 684](https://peps.python.org/pep-0684/), [PEP 734](https://peps.python.org/pep-0734/), and [concurrent.interpreters](https://docs.python.org/3/library/concurrent.interpreters.html#module-concurrent.interpreters).

sys.implementation may contain additional attributes specific to the Python implementation. These non-standard attributes must start with an underscore, and are not described here. Regardless of its contents, sys.implementation will not change during a run of the interpreter, nor between implementation versions. (It may change between Python language versions, however.) See [PEP 421](https://peps.python.org/pep-0421/) for more information.

Added in version 3.3.

Changed in version 3.14: Added supports_isolated_interpreters field.

Note

The addition of new required attributes must go through the normal PEP process. See [PEP 421](https://peps.python.org/pep-0421/) for more information.     sys.int_info

A [named tuple](https://docs.python.org/3/glossary.html#term-named-tuple) that holds information about Python’s internal representation of integers. The attributes are read only.   int_info.bits_per_digit

The number of bits held in each digit. Python integers are stored internally in base 2**int_info.bits_per_digit.    int_info.sizeof_digit

The size in bytes of the C type used to represent a digit.    int_info.default_max_str_digits
