---
title: "sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 19)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sys.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 19)."
relates_to:
  - by-subject/python/3/python-3-library-sys.md
  - by-subject/python/3/python-3-library-sys-9.md
  - by-subject/python/3/python-3-library-sys-11.md
---

# sys — System-specific parameters and functions

> Source: https://docs.python.org/3/library/sys.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 19).

## sys — System-specific parameters and functions (continued 19)

Changed in version 3.2: getfilesystemencoding() result cannot be None anymore.

Changed in version 3.6: Windows is no longer guaranteed to return 'mbcs'. See [PEP 529](https://peps.python.org/pep-0529/) and _enablelegacywindowsfsencoding() for more information.

Changed in version 3.7: Return 'utf-8' if the [Python UTF-8 Mode](by-subject/python/3/python-3-library-os.md) is enabled.     sys.getfilesystemencodeerrors()

Get the [filesystem error handler](https://docs.python.org/3/glossary.html#term-filesystem-encoding-and-error-handler): the error handler used with the filesystem encoding to convert between Unicode filenames and bytes filenames. The filesystem encoding is returned from getfilesystemencoding().

[os.fsencode()](by-subject/python/3/python-3-library-os.md) and [os.fsdecode()](by-subject/python/3/python-3-library-os.md) should be used to ensure that the correct encoding and errors mode are used.

The [filesystem encoding and error handler](https://docs.python.org/3/glossary.html#term-filesystem-encoding-and-error-handler) are configured at Python startup by the [PyConfig_Read()](https://docs.python.org/3/c-api/init_config.html#c.PyConfig_Read) function: see [filesystem_encoding](https://docs.python.org/3/c-api/init_config.html#c.PyConfig.filesystem_encoding) and [filesystem_errors](https://docs.python.org/3/c-api/init_config.html#c.PyConfig.filesystem_errors) members of [PyConfig](https://docs.python.org/3/c-api/init_config.html#c.PyConfig).

Added in version 3.6.     sys.get_int_max_str_digits()

Returns the current value for the [integer string conversion length limitation](https://docs.python.org/3/builtins/stdtypes.html#int-max-str-digits). See also set_int_max_str_digits().

Added in version 3.11.     sys.get_lazy_imports()

Returns the current lazy imports mode as a string.
- "normal": Only imports explicitly marked with the lazy keyword are lazy
- "all": All top-level imports are potentially lazy

See also set_lazy_imports() and [PEP 810](https://peps.python.org/pep-0810/).

Added in version 3.15.     sys.get_lazy_imports_filter()

## sys — System-specific parameters and functions (continued 20)

Returns the current lazy imports filter function, or None if no filter is set.

The filter function is called for every potentially lazy import to determine whether it should actually be lazy. See set_lazy_imports_filter() for details on the filter function signature.

Added in version 3.15.     sys.getrefcount(object)

Return the reference count of the object. The count returned is generally one higher than you might expect, because it includes the (temporary) reference as an argument to getrefcount().

Note that the returned value may not actually reflect how many references to the object are actually held. For example, some objects are [immortal](https://docs.python.org/3/glossary.html#term-immortal) and have a very high refcount that does not reflect the actual number of references. Consequently, do not rely on the returned value to be accurate, other than a value of 0 or 1.

CPython implementation detail: [Immortal](https://docs.python.org/3/glossary.html#term-immortal) objects with a large reference count can be identified via _is_immortal().

Changed in version 3.12: Immortal objects have very large refcounts that do not match the actual number of references to the object.     sys.getrecursionlimit()

Return the current value of the recursion limit, the maximum depth of the Python interpreter stack. This limit prevents infinite recursion from causing an overflow of the C stack and crashing Python. It can be set by setrecursionlimit().    sys.getsizeof(object[, default])

Return the size of an object in bytes. The object can be any type of object. All built-in objects will return correct results, but this does not have to hold true for third-party extensions as it is implementation specific.

Only the memory consumption directly attributed to the object is accounted for, not the memory consumption of objects it refers to.
