---
title: "concurrent.futures — Launching parallel tasks: Module Functions   concurrent.futures.wait(fs, timeout=None, return_when="
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/concurrent.futures.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use concurrent.futures — Launching parallel tasks: Module Functions   concurrent.futures.wait(fs, timeout=None, return_when=."
relates_to:
  - by-subject/python/3/python-3-library-concurrent-futures.md
  - by-subject/python/3/python-3-library-concurrent-futures-8.md
---

# concurrent.futures — Launching parallel tasks

> Source: https://docs.python.org/3/library/concurrent.futures.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use concurrent.futures — Launching parallel tasks: Module Functions   concurrent.futures.wait(fs, timeout=None, return_when=.

## Module Functions   concurrent.futures.wait(fs, timeout=None, return_when=ALL_COMPLETED) (cont. 1)

Returns an iterator over the Future instances (possibly created by different Executor instances) given by fs that yields futures as they complete (finished or cancelled futures). Any futures given by fs that are duplicated will be returned once. Any futures that completed before as_completed() is called will be yielded first. The returned iterator raises a [TimeoutError](https://docs.python.org/3/builtins/exceptions.html#TimeoutError) if [__next__()](https://docs.python.org/3/builtins/stdtypes.html#iterator.__next__) is called and the result isn’t available after timeout seconds from the original call to as_completed(). timeout can be an int or float. If timeout is not specified or None, there is no limit to the wait time.

See also  [PEP 3148](https://peps.python.org/pep-3148/) – futures - execute computations asynchronously

The proposal which described this feature for inclusion in the Python standard library.

## Exception classes   exception concurrent.futures.CancelledError

Raised when a future is cancelled.    exception concurrent.futures.TimeoutError

A deprecated alias of TimeoutError, raised when a future operation exceeds the given timeout.

Changed in version 3.11: This class was made an alias of TimeoutError.     exception concurrent.futures.BrokenExecutor

Derived from [RuntimeError](https://docs.python.org/3/builtins/exceptions.html#RuntimeError), this exception class is raised when an executor is broken for some reason, and cannot be used to submit or execute new tasks.

Added in version 3.7.     exception concurrent.futures.InvalidStateError

Raised when an operation is performed on a future that is not allowed in the current state.

Added in version 3.8.     exception concurrent.futures.thread.BrokenThreadPool

Derived from BrokenExecutor, this exception class is raised when one of the workers of a ThreadPoolExecutor has failed initializing.

Added in version 3.7.     exception concurrent.futures.interpreter.BrokenInterpreterPool

Derived from BrokenThreadPool, this exception class is raised when one of the workers of a InterpreterPoolExecutor has failed initializing.

Added in version 3.14.     exception concurrent.futures.process.BrokenProcessPool

Derived from BrokenExecutor (formerly [RuntimeError](https://docs.python.org/3/builtins/exceptions.html#RuntimeError)), this exception class is raised when one of the workers of a ProcessPoolExecutor has terminated in a non-clean fashion (for example, if it was killed from the outside).

Added in version 3.3.
