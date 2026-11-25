---
title: "sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 23)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sys.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 23)."
relates_to:
  - by-subject/python/3/python-3-library-sys.md
  - by-subject/python/3/python-3-library-sys-11.md
  - by-subject/python/3/python-3-library-sys-13.md
---

# sys — System-specific parameters and functions

> Source: https://docs.python.org/3/library/sys.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 23).

## sys — System-specific parameters and functions (continued 23)

Return a named tuple describing the Windows version currently running. The named elements are major, minor, build, platform, service_pack, service_pack_minor, service_pack_major, suite_mask, product_type and platform_version. service_pack contains a string, platform_version a 3-tuple and all other values are integers. The components can also be accessed by name, so sys.getwindowsversion()[0] is equivalent to sys.getwindowsversion().major. For compatibility with prior versions, only the first 5 elements are retrievable by indexing.

platform will be 2 (VER_PLATFORM_WIN32_NT).

product_type may be one of the following values:

|  Constant |   Meaning |
|  1 (VER_NT_WORKSTATION) |   The system is a workstation. |
|  2 (VER_NT_DOMAIN_CONTROLLER) |   The system is a domain controller. |
|  3 (VER_NT_SERVER) |   The system is a server, but not a domain controller. |

This function wraps the Win32 GetVersionEx() function; see the Microsoft documentation on OSVERSIONINFOEX() for more information about these fields.

platform_version returns the major version, minor version and build number of the current operating system, rather than the version that is being emulated for the process. It is intended for use in logging rather than for feature detection.

Note

platform_version derives the version from kernel32.dll which can be of a different version than the OS version. Please use [platform](https://docs.python.org/3/library/platform.html#module-platform) module for achieving accurate OS version.

[Availability](https://docs.python.org/3/library/intro.html#availability): Windows.

Changed in version 3.2: Changed to a named tuple and added service_pack_minor, service_pack_major, suite_mask, and product_type.

Changed in version 3.6: Added platform_version     sys.get_asyncgen_hooks()

## sys — System-specific parameters and functions (continued 24)

Returns an asyncgen_hooks object, which is similar to a [namedtuple](by-subject/python/3/python-3-library-collections.md) of the form (firstiter, finalizer), where firstiter and finalizer are expected to be either None or functions which take an [asynchronous generator iterator](https://docs.python.org/3/glossary.html#term-asynchronous-generator-iterator) as an argument, and are used to schedule finalization of an asynchronous generator by an event loop.

Added in version 3.6: See [PEP 525](https://peps.python.org/pep-0525/) for more details.

Note

This function has been added on a provisional basis (see [PEP 411](https://peps.python.org/pep-0411/) for details.)     sys.get_coroutine_origin_tracking_depth()

Get the current coroutine origin tracking depth, as set by set_coroutine_origin_tracking_depth().

Added in version 3.7.

Note

This function has been added on a provisional basis (see [PEP 411](https://peps.python.org/pep-0411/) for details.) Use it only for debugging purposes.     sys.hash_info

A [named tuple](https://docs.python.org/3/glossary.html#term-named-tuple) giving parameters of the numeric hash implementation. For more details about hashing of numeric types, see [Hashing of numeric types](https://docs.python.org/3/builtins/stdtypes.html#numeric-hash).   hash_info.width

The width in bits used for hash values    hash_info.modulus

The prime modulus P used for numeric hash scheme    hash_info.inf

The hash value returned for a positive infinity    hash_info.nan

(This attribute is no longer used)    hash_info.imag

The multiplier used for the imaginary part of a complex number    hash_info.algorithm

The name of the algorithm for hashing of str, bytes, and memoryview    hash_info.hash_bits

The internal output size of the hash algorithm    hash_info.seed_bits

The size of the seed key of the hash algorithm    hash_info.cutoff

Cutoff for small string DJBX33A optimization in range [1, cutoff).

Added in version 3.2.
