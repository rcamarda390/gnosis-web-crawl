---
title: "sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 41)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sys.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 41)."
relates_to:
  - by-subject/python/3/python-3-library-sys.md
  - by-subject/python/3/python-3-library-sys-20.md
  - by-subject/python/3/python-3-library-sys-22.md
---

# sys — System-specific parameters and functions

> Source: https://docs.python.org/3/library/sys.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 41).

## sys — System-specific parameters and functions (continued 41)

Changed in version 3.7: 'opcode' event type added; [f_trace_lines](https://docs.python.org/3/reference/datamodel.html#frame.f_trace_lines) and [f_trace_opcodes](https://docs.python.org/3/reference/datamodel.html#frame.f_trace_opcodes) attributes added to frames     sys.set_asyncgen_hooks([firstiter] [, finalizer])

Accepts two optional keyword arguments which are callables that accept an [asynchronous generator iterator](https://docs.python.org/3/glossary.html#term-asynchronous-generator-iterator) as an argument. The firstiter callable will be called when an asynchronous generator is iterated for the first time. The finalizer will be called when an asynchronous generator is about to be garbage collected.

Raises an auditing event sys.set_asyncgen_hooks_firstiter with no arguments.

Raises an auditing event sys.set_asyncgen_hooks_finalizer with no arguments.

Two auditing events are raised because the underlying API consists of two calls, each of which must raise its own event.

Added in version 3.6: See [PEP 525](https://peps.python.org/pep-0525/) for more details, and for a reference example of a finalizer method see the implementation of asyncio.BaseEventLoop._asyncgen_finalizer_hook in [Lib/asyncio/base_events.py](https://github.com/python/cpython/tree/3.15/Lib/asyncio/base_events.py)

Note

This function has been added on a provisional basis (see [PEP 411](https://peps.python.org/pep-0411/) for details.)     sys.set_coroutine_origin_tracking_depth(depth)

Allows enabling or disabling coroutine origin tracking. When enabled, the cr_origin attribute on coroutine objects will contain a tuple of (filename, line number, function name) tuples describing the traceback where the coroutine object was created, with the most recent call first. When disabled, cr_origin will be None.

To enable, pass a depth value greater than zero; this sets the number of frames whose information will be captured. To disable, set depth to zero.

This setting is thread-specific.

Added in version 3.7.

Note

## sys — System-specific parameters and functions (continued 42)

This function has been added on a provisional basis (see [PEP 411](https://peps.python.org/pep-0411/) for details.) Use it only for debugging purposes.     sys.activate_stack_trampoline(backend, /)

Activate the stack profiler trampoline backend. The only supported backend is "perf".

Stack trampolines cannot be activated if the JIT is active.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux.

Added in version 3.12.

See also
- [Python support for the perf map compatible profilers](https://docs.python.org/3/howto/perf_profiling.html#perf-profiling)
- [https://perf.wiki.kernel.org](https://perf.wiki.kernel.org)      sys.deactivate_stack_trampoline()

Deactivate the current stack profiler trampoline backend.

If no stack profiler is activated, this function has no effect.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux.

Added in version 3.12.     sys.is_stack_trampoline_active()

Return True if a stack profiler trampoline is active.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux.

Added in version 3.12.     sys.remote_exec(pid, script)

Executes script, a file containing Python code in the remote process with the given pid.

This function returns immediately, and the code will be executed by the target process’s main thread at the next available opportunity, similarly to how signals are handled. There is no interface to determine when the code has been executed. The caller is responsible for making sure that the file still exists whenever the remote process tries to read it and that it hasn’t been overwritten.

The remote process must be running a CPython interpreter of the same major and minor version as the local process. If either the local or remote interpreter is pre-release (alpha, beta, or release candidate) then the local and remote interpreters must be the same exact version.

See [Remote debugging attachment protocol](https://docs.python.org/3/howto/remote_debugging.html#remote-debugging) for more information about the remote debugging mechanism.
