---
title: "sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 21)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sys.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 21)."
relates_to:
  - by-subject/python/3/python-3-library-sys.md
  - by-subject/python/3/python-3-library-sys-10.md
  - by-subject/python/3/python-3-library-sys-12.md
---

# sys — System-specific parameters and functions

> Source: https://docs.python.org/3/library/sys.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 21).

## sys — System-specific parameters and functions (continued 21)

If given, default will be returned if the object does not provide means to retrieve the size. Otherwise a [TypeError](https://docs.python.org/3/builtins/exceptions.html#TypeError) will be raised.

getsizeof() calls the object’s __sizeof__ method and adds an additional garbage collector overhead if the object is managed by the garbage collector.

See [recursive sizeof recipe](https://code.activestate.com/recipes/577504-compute-memory-footprint-of-an-object-and-its-cont/) for an example of using getsizeof() recursively to find the size of containers and all their contents.    sys.getswitchinterval()

Return the interpreter’s “thread switch interval” in seconds; see setswitchinterval().

Added in version 3.2.     sys._getframe([depth])

Return a frame object from the call stack. If optional integer depth is given, return the frame object that many calls below the top of the stack. If that is deeper than the call stack, [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) is raised. The default for depth is zero, returning the frame at the top of the call stack.

Raises an auditing event sys._getframe with argument frame.

CPython implementation detail: This function should be used for internal and specialized purposes only. It is not guaranteed to exist in all implementations of Python.     sys._getframemodulename([depth])

Return the name of a module from the call stack. If optional integer depth is given, return the module that many calls below the top of the stack. If that is deeper than the call stack, or if the module is unidentifiable, None is returned. The default for depth is zero, returning the module at the top of the call stack.

Raises an auditing event sys._getframemodulename with argument depth.

CPython implementation detail: This function should be used for internal and specialized purposes only. It is not guaranteed to exist in all implementations of Python.

Added in version 3.12.     sys.getobjects(limit[, type])

## sys — System-specific parameters and functions (continued 22)

This function only exists if CPython was built using the specialized configure option [--with-trace-refs](https://docs.python.org/3/using/configure.html#cmdoption-with-trace-refs). It is intended only for debugging garbage-collection issues.

Return a list of up to limit dynamically allocated Python objects. If type is given, only objects of that exact type (not subtypes) are included.

Objects from the list are not safe to use. Specifically, the result will include objects from all interpreters that share their object allocator state (that is, ones created with [PyInterpreterConfig.use_main_obmalloc](https://docs.python.org/3/c-api/subinterpreters.html#c.PyInterpreterConfig.use_main_obmalloc) set to 1 or using [Py_NewInterpreter()](https://docs.python.org/3/c-api/subinterpreters.html#c.Py_NewInterpreter), and the [main interpreter](https://docs.python.org/3/c-api/subinterpreters.html#sub-interpreter-support)). Mixing objects from different interpreters may lead to crashes or other unexpected behavior.

CPython implementation detail: This function should be used for specialized purposes only. It is not guaranteed to exist in all implementations of Python.

Changed in version 3.14: The result may include objects from other interpreters.     sys.getprofile()

Get the profiler function as set by setprofile().    sys.gettrace()

Get the trace function as set by settrace().

CPython implementation detail: The gettrace() function is intended only for implementing debuggers, profilers, coverage tools and the like. Its behavior is part of the implementation platform, rather than part of the language definition, and thus may not be available in all Python implementations.     sys.getwindowsversion()
