---
title: "sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 17)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sys.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 17)."
relates_to:
  - by-subject/python/3/python-3-library-sys.md
  - by-subject/python/3/python-3-library-sys-8.md
  - by-subject/python/3/python-3-library-sys-10.md
---

# sys — System-specific parameters and functions

> Source: https://docs.python.org/3/library/sys.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 17).

## sys — System-specific parameters and functions (continued 17)

The attribute sys.float_info.dig needs further explanation. If s is any string representing a decimal number with at most sys.float_info.dig significant digits, then converting s to a float and back again will recover a string representing the same decimal value:

```
>>> import sys
>>> sys.float_info.dig
15
>>> s = '3.14159265358979'    # decimal string with 15 significant digits
>>> format(float(s), '.15g')  # convert to float and back -> same value
'3.14159265358979'

```

But for strings with more than sys.float_info.dig significant digits, this isn’t always true:

```
>>> s = '9876543211234567'    # 16 significant digits is too many!
>>> format(float(s), '.16g')  # conversion changes value
'9876543211234568'

```

     sys.float_repr_style

A string indicating how the [repr()](https://docs.python.org/3/builtins/functions.html#repr) function behaves for floats. If the string has value 'short' then for a finite float x, repr(x) aims to produce a short string with the property that float(repr(x)) == x. This is the usual behaviour in Python 3.1 and later. Otherwise, float_repr_style has value 'legacy' and repr(x) behaves in the same way as it did in versions of Python prior to 3.1.

Added in version 3.1.     sys.getallocatedblocks()

Return the number of memory blocks currently allocated by the interpreter, regardless of their size. This function is mainly useful for tracking and debugging memory leaks. Because of the interpreter’s internal caches, the result can vary from call to call; you may have to call _clear_internal_caches() and [gc.collect()](https://docs.python.org/3/library/gc.html#gc.collect) to get more predictable results.

If a Python build or implementation cannot reasonably compute this information, getallocatedblocks() is allowed to return 0 instead.

Added in version 3.4.     sys.getunicodeinternedsize()

Return the number of unicode objects that have been interned.

Added in version 3.12.     sys.getandroidapilevel()

## sys — System-specific parameters and functions (continued 18)

Return the major component of the Android API level that Python was built against, as an integer. For runtime version information, see [platform.android_ver()](https://docs.python.org/3/library/platform.html#platform.android_ver).

[Availability](https://docs.python.org/3/library/intro.html#availability): Android.

Added in version 3.7.     sys.getdefaultencoding()

Return 'utf-8'. This is the name of the default string encoding, used in methods like [str.encode()](https://docs.python.org/3/builtins/stdtypes.html#str.encode).    sys.getdlopenflags()

Return the current value of the flags that are used for dlopen() calls. Symbolic names for the flag values can be found in the [os](by-subject/python/3/python-3-library-os.md) module (RTLD_xxx constants, e.g. [os.RTLD_LAZY](by-subject/python/3/python-3-library-os.md)).

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix.     sys.getfilesystemencoding()

Get the [filesystem encoding](https://docs.python.org/3/glossary.html#term-filesystem-encoding-and-error-handler): the encoding used with the filesystem error handler to convert between Unicode filenames and bytes filenames. The filesystem error handler is returned from getfilesystemencodeerrors().

For best compatibility, str should be used for filenames in all cases, although representing filenames as bytes is also supported. Functions accepting or returning filenames should support either str or bytes and internally convert to the system’s preferred representation.

[os.fsencode()](by-subject/python/3/python-3-library-os.md) and [os.fsdecode()](by-subject/python/3/python-3-library-os.md) should be used to ensure that the correct encoding and errors mode are used.

The [filesystem encoding and error handler](https://docs.python.org/3/glossary.html#term-filesystem-encoding-and-error-handler) are configured at Python startup by the [PyConfig_Read()](https://docs.python.org/3/c-api/init_config.html#c.PyConfig_Read) function: see [filesystem_encoding](https://docs.python.org/3/c-api/init_config.html#c.PyConfig.filesystem_encoding) and [filesystem_errors](https://docs.python.org/3/c-api/init_config.html#c.PyConfig.filesystem_errors) members of [PyConfig](https://docs.python.org/3/c-api/init_config.html#c.PyConfig).
