---
title: "1. Command line and environment: 1.2. Environment variables (cont. 4)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/using/cmdline.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use 1. Command line and environment: 1.2. Environment variables (cont. 4)."
relates_to:
  - by-subject/python/3/python-3-using-cmdline.md
  - by-subject/python/3/python-3-using-cmdline-10.md
  - by-subject/python/3/python-3-using-cmdline-12.md
---

# 1. Command line and environment

> Source: https://docs.python.org/3/using/cmdline.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 1. Command line and environment: 1.2. Environment variables (cont. 4).

## 1.2. Environment variables (cont. 4)

If this environment variable is set, sys.argv[0] will be set to its value instead of the value got through the C runtime. Only works on macOS.    PYTHONWARNINGS

This is equivalent to the -W option. If set to a comma separated string, it is equivalent to specifying -W multiple times, with filters later in the list taking precedence over those earlier in the list.

The simplest settings apply a particular action unconditionally to all warnings emitted by a process (even those that are otherwise ignored by default):

```
PYTHONWARNINGS=default  # Warn once per call location
PYTHONWARNINGS=error    # Convert to exceptions
PYTHONWARNINGS=always   # Warn every time
PYTHONWARNINGS=all      # Same as PYTHONWARNINGS=always
PYTHONWARNINGS=module   # Warn once per calling module
PYTHONWARNINGS=once     # Warn once per Python process
PYTHONWARNINGS=ignore   # Never warn

```

See [The Warnings Filter](https://docs.python.org/3/library/warnings.html#warning-filter) and [Describing Warning Filters](https://docs.python.org/3/library/warnings.html#describing-warning-filters) for more details.

Changed in version 3.15: Added regular expression support for message and module.     PYTHONFAULTHANDLER

If this environment variable is set to a non-empty string, [faulthandler.enable()](https://docs.python.org/3/library/faulthandler.html#faulthandler.enable) is called at startup: install a handler for [SIGSEGV](https://docs.python.org/3/library/signal.html#signal.SIGSEGV), [SIGFPE](https://docs.python.org/3/library/signal.html#signal.SIGFPE), [SIGABRT](https://docs.python.org/3/library/signal.html#signal.SIGABRT), [SIGBUS](https://docs.python.org/3/library/signal.html#signal.SIGBUS) and [SIGILL](https://docs.python.org/3/library/signal.html#signal.SIGILL) signals to dump the Python traceback. This is equivalent to -X faulthandler option.

Added in version 3.3.     PYTHONTRACEMALLOC

## 1.2. Environment variables (cont. 5)

If this environment variable is set to a non-empty string, start tracing Python memory allocations using the [tracemalloc](https://docs.python.org/3/library/tracemalloc.html#module-tracemalloc) module. The value of the variable is the maximum number of frames stored in a traceback of a trace. For example, PYTHONTRACEMALLOC=1 stores only the most recent frame. See the [tracemalloc.start()](https://docs.python.org/3/library/tracemalloc.html#tracemalloc.start) function for more information. This is equivalent to setting the -X tracemalloc option.

Added in version 3.4.     PYTHONPROFILEIMPORTTIME

If this environment variable is set to 1, Python will show how long each import takes. If set to 2, Python will include output for imported modules that have already been loaded. This is equivalent to setting the -X importtime option.

Added in version 3.7.

Changed in version 3.14: Added PYTHONPROFILEIMPORTTIME=2 to also trace imports of loaded modules.     PYTHONASYNCIODEBUG

If this environment variable is set to a non-empty string, enable the [debug mode](https://docs.python.org/3/library/asyncio-dev.html#asyncio-debug-mode) of the [asyncio](https://docs.python.org/3/library/asyncio.html#module-asyncio) module.

Added in version 3.4.     PYTHONMALLOC

Set the Python memory allocators and/or install debug hooks.
