---
title: "sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 37)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sys.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 37)."
relates_to:
  - by-subject/python/3/python-3-library-sys.md
  - by-subject/python/3/python-3-library-sys-18.md
  - by-subject/python/3/python-3-library-sys-20.md
---

# sys — System-specific parameters and functions

> Source: https://docs.python.org/3/library/sys.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 37).

## sys — System-specific parameters and functions (continued 37)

Set the system’s profile function, which allows you to implement a Python source code profiler in Python. See chapter [profile — Pure Python profiler](https://docs.python.org/3/library/profile.html#profile) for more information on the Python profiler. The system’s profile function is called similarly to the system’s trace function (see settrace()), but it is called with different events, for example it isn’t called for each executed line of code (only on call and return, but the return event is reported even when an exception has been set). The function is thread-specific, but there is no way for the profiler to know about context switches between threads, so it does not make sense to use this in the presence of multiple threads. Also, its return value is not used, so it can simply return None. Error in the profile function will cause itself unset.

Note

The same tracing mechanism is used for setprofile() as settrace(). To trace calls with setprofile() inside a tracing function (e.g. in a debugger breakpoint), see call_tracing().

Profile functions should have three arguments: frame, event, and arg. frame is the current stack frame. event is a string: 'call', 'return', 'c_call', 'c_return', or 'c_exception'. arg depends on the event type.

The events have the following meaning:  'call'

A function is called (or some other code block entered). The profile function is called; arg is None.  'return'

A function (or other code block) is about to return. The profile function is called; arg is the value that will be returned, or None if the event is caused by an exception being raised.  'c_call'

A C function is about to be called. This may be an extension function or a built-in. arg is the C function object.  'c_return'

A C function has returned. arg is the C function object.  'c_exception'

A C function has raised an exception. arg is the C function object.

## sys — System-specific parameters and functions (continued 38)

Raises an auditing event sys.setprofile with no arguments.    sys.setrecursionlimit(limit)

Set the maximum depth of the Python interpreter stack to limit. This limit prevents infinite recursion from causing an overflow of the C stack and crashing Python.

The highest possible limit is platform-dependent. A user may need to set the limit higher when they have a program that requires deep recursion and a platform that supports a higher limit. This should be done with care, because a too-high limit can lead to a crash.

If the new limit is too low at the current recursion depth, a [RecursionError](https://docs.python.org/3/builtins/exceptions.html#RecursionError) exception is raised.

Changed in version 3.5.1: A [RecursionError](https://docs.python.org/3/builtins/exceptions.html#RecursionError) exception is now raised if the new limit is too low at the current recursion depth.     sys.setswitchinterval(interval)

Set the interpreter’s thread switch interval (in seconds). This floating-point value determines the ideal duration of the “timeslices” allocated to concurrently running Python threads. Please note that the actual value can be higher, especially if long-running internal functions or methods are used. Also, which thread becomes scheduled at the end of the interval is the operating system’s decision. The interpreter doesn’t have its own scheduler.

Added in version 3.2.     sys.settrace(tracefunc)

Set the system’s trace function, which allows you to implement a Python source code debugger in Python. The function is thread-specific; for a debugger to support multiple threads, it must register a trace function using settrace() for each thread being debugged or use [threading.settrace()](https://docs.python.org/3/library/threading.html#threading.settrace).

Trace functions should have three arguments: frame, event, and arg. frame is the [current stack frame](https://docs.python.org/3/reference/datamodel.html#frame-objects). event is a string: 'call', 'line', 'return', 'exception' or 'opcode'. arg depends on the event type.
