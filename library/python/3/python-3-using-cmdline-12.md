---
title: "1. Command line and environment: 1.2. Environment variables (cont. 6)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/using/cmdline.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use 1. Command line and environment: 1.2. Environment variables (cont. 6)."
relates_to:
  - by-subject/python/3/python-3-using-cmdline.md
  - by-subject/python/3/python-3-using-cmdline-11.md
  - by-subject/python/3/python-3-using-cmdline-13.md
---

# 1. Command line and environment

> Source: https://docs.python.org/3/using/cmdline.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 1. Command line and environment: 1.2. Environment variables (cont. 6).

## 1.2. Environment variables (cont. 6)

Set the family of memory allocators used by Python:
- default: use the [default memory allocators](https://docs.python.org/3/c-api/memory.html#default-memory-allocators).
- malloc: use the malloc() function of the C library for all domains ([PYMEM_DOMAIN_RAW](https://docs.python.org/3/c-api/memory.html#c.PYMEM_DOMAIN_RAW), [PYMEM_DOMAIN_MEM](https://docs.python.org/3/c-api/memory.html#c.PYMEM_DOMAIN_MEM), [PYMEM_DOMAIN_OBJ](https://docs.python.org/3/c-api/memory.html#c.PYMEM_DOMAIN_OBJ)).
- pymalloc: use the [pymalloc allocator](https://docs.python.org/3/c-api/memory.html#pymalloc) for [PYMEM_DOMAIN_MEM](https://docs.python.org/3/c-api/memory.html#c.PYMEM_DOMAIN_MEM) and [PYMEM_DOMAIN_OBJ](https://docs.python.org/3/c-api/memory.html#c.PYMEM_DOMAIN_OBJ) domains and use the malloc() function for the [PYMEM_DOMAIN_RAW](https://docs.python.org/3/c-api/memory.html#c.PYMEM_DOMAIN_RAW) domain.
- mimalloc: use the [mimalloc allocator](https://docs.python.org/3/c-api/memory.html#mimalloc) for [PYMEM_DOMAIN_MEM](https://docs.python.org/3/c-api/memory.html#c.PYMEM_DOMAIN_MEM) and [PYMEM_DOMAIN_OBJ](https://docs.python.org/3/c-api/memory.html#c.PYMEM_DOMAIN_OBJ) domains and use the malloc() function for the [PYMEM_DOMAIN_RAW](https://docs.python.org/3/c-api/memory.html#c.PYMEM_DOMAIN_RAW) domain.

Install [debug hooks](https://docs.python.org/3/c-api/memory.html#pymem-debug-hooks):
- debug: install debug hooks on top of the [default memory allocators](https://docs.python.org/3/c-api/memory.html#default-memory-allocators).
- malloc_debug: same as malloc but also install debug hooks.
- pymalloc_debug: same as pymalloc but also install debug hooks.
- mimalloc_debug: same as mimalloc but also install debug hooks.

Note

In the [free-threaded](https://docs.python.org/3/glossary.html#term-free-threading) build, the malloc, malloc_debug, pymalloc, and pymalloc_debug values are not supported. Only default, debug, mimalloc, and mimalloc_debug are accepted.

Added in version 3.6.

Changed in version 3.7: Added the "default" allocator.     PYTHONMALLOCSTATS

If set to a non-empty string, Python will print statistics of the [pymalloc memory allocator](https://docs.python.org/3/c-api/memory.html#pymalloc) or the [mimalloc memory allocator](https://docs.python.org/3/c-api/memory.html#mimalloc) (whichever is in use) every time a new object arena is created, and on shutdown.

## 1.2. Environment variables (cont. 7)

This variable is ignored if the PYTHONMALLOC environment variable is used to force the malloc() allocator of the C library, or if Python is configured without both pymalloc and mimalloc support.

Changed in version 3.6: This variable can now also be used on Python compiled in release mode. It now has no effect if set to an empty string.     PYTHON_PYMALLOC_HUGEPAGES

If set to a non-zero integer, enable huge page support for [pymalloc](https://docs.python.org/3/c-api/memory.html#pymalloc) arenas. Set to 0 or unset to disable. Python must be compiled with [--with-pymalloc-hugepages](https://docs.python.org/3/using/configure.html#cmdoption-with-pymalloc-hugepages) for this variable to have any effect.

When enabled, arena allocation uses MAP_HUGETLB (Linux) or MEM_LARGE_PAGES (Windows) with automatic fallback to regular pages if huge pages are not available.

Warning

On Linux, if the huge-page pool is exhausted, page faults — including copy-on-write faults triggered by [os.fork()](by-subject/python/3/python-3-library-os.md) — deliver SIGBUS and kill the process. Only enable this in environments where the huge-page pool is properly sized and fork-safety is not a concern.

On Windows you need a special privilege. See the [Windows documentation for large pages](https://learn.microsoft.com/windows/win32/memory/large-page-support) for details. Python will fail on startup if the required privilege [SeLockMemoryPrivilege](https://learn.microsoft.com/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/lock-pages-in-memory) is not held by the user.

Added in version 3.15.     PYTHONLEGACYWINDOWSFSENCODING

If set to a non-empty string, the default [filesystem encoding and error handler](https://docs.python.org/3/glossary.html#term-filesystem-encoding-and-error-handler) mode will revert to their pre-3.6 values of ‘mbcs’ and ‘replace’, respectively. Otherwise, the new defaults ‘utf-8’ and ‘surrogatepass’ are used.
