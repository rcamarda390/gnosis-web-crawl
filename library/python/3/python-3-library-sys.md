---
title: "sys — System-specific parameters and functions"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sys.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sys — System-specific parameters and functions."
relates_to:
  - by-subject/python/3/python-3-library-sys-2.md
---

# sys — System-specific parameters and functions

> Source: https://docs.python.org/3/library/sys.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sys — System-specific parameters and functions.

This module provides access to some variables used or maintained by the interpreter and to functions that interact strongly with the interpreter. It is always available. Unless explicitly noted otherwise, all variables are read-only.   sys.abi_info

Added in version 3.15.

An object containing information about the ABI of the currently running Python interpreter. It should include information that affect the CPython ABI in ways that require a specific build of the interpreter chosen from variants that can co-exist on a single machine. For example, it does not encode the base OS (Linux or Windows), but does include pointer size since some systems support both 32- and 64-bit builds. The available entries are the same on all platforms; e.g. pointer_size is available even on 64-bit-only architectures.

The following attributes are available:   abi_info.pointer_bits

The width of pointers in bits, as an integer, equivalent to 8 * sizeof(void *). Usually, this is 32 or 64.    abi_info.free_threaded

A Boolean indicating whether the interpreter was built with [free threading](https://docs.python.org/3/glossary.html#term-free-threading) support. This reflects either the presence of the [--disable-gil](https://docs.python.org/3/using/configure.html#cmdoption-disable-gil) configure option (on Unix) or setting the DisableGil property (on Windows).    abi_info.debug

A Boolean indicating whether the interpreter was built in [debug mode](https://docs.python.org/3/using/configure.html#debug-build). This reflects either the presence of the [--with-pydebug](https://docs.python.org/3/using/configure.html#cmdoption-with-pydebug) configure option (on Unix) or the Debug configuration (on Windows).    abi_info.byteorder

A string indicating the native byte order, either 'big' or 'little'. This is the same as the byteorder attribute.     sys.abiflags

On POSIX systems where Python was built with the standard configure script, this contains the ABI flags as specified by [PEP 3149](https://peps.python.org/pep-3149/).

Added in version 3.2.

## sys — System-specific parameters and functions (continued 1)

Changed in version 3.8: Default flags became an empty string (m flag for pymalloc has been removed).

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix.     sys.addaudithook(hook)

Append the callable hook to the list of active auditing hooks for the current (sub)interpreter.

When an auditing event is raised through the sys.audit() function, each hook will be called in the order it was added with the event name and the tuple of arguments. Native hooks added by [PySys_AddAuditHook()](https://docs.python.org/3/c-api/sys.html#c.PySys_AddAuditHook) are called first, followed by hooks added in the current (sub)interpreter. Hooks can then log the event, raise an exception to abort the operation, or terminate the process entirely.

Note that audit hooks are primarily for collecting information about internal or otherwise unobservable actions, whether by Python or libraries written in Python. They are not suitable for implementing a “sandbox”. In particular, malicious code can trivially disable or bypass hooks added using this function. At a minimum, any security-sensitive hooks must be added using the C API [PySys_AddAuditHook()](https://docs.python.org/3/c-api/sys.html#c.PySys_AddAuditHook) before initialising the runtime, and any modules allowing arbitrary memory modification (such as [ctypes](https://docs.python.org/3/library/ctypes.html#module-ctypes)) should be completely removed or closely monitored.

Calling sys.addaudithook() will itself raise an auditing event named sys.addaudithook with no arguments. If any existing hooks raise an exception derived from [RuntimeError](https://docs.python.org/3/builtins/exceptions.html#RuntimeError), the new hook will not be added and the exception suppressed. As a result, callers cannot assume that their hook has been added unless they control all existing hooks.

See the [audit events table](https://docs.python.org/3/library/audit_events.html#audit-events) for all events raised by CPython, and [PEP 578](https://peps.python.org/pep-0578/) for the original design discussion.

Added in version 3.8.
