---
title: "concurrent.futures — Launching parallel tasks: Future Objects (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/concurrent.futures.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use concurrent.futures — Launching parallel tasks: Future Objects (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-library-concurrent-futures.md
  - by-subject/python/3/python-3-library-concurrent-futures-7.md
  - by-subject/python/3/python-3-library-concurrent-futures-9.md
---

# concurrent.futures — Launching parallel tasks

> Source: https://docs.python.org/3/library/concurrent.futures.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use concurrent.futures — Launching parallel tasks: Future Objects (cont. 1).

## Future Objects (cont. 1)

If the call completed without raising, None is returned.    add_done_callback(fn)

Attaches the callable fn to the future. fn will be called, with the future as its only argument, when the future is cancelled or finishes running.

Added callables are called in the order that they were added and are always called in a thread belonging to the process that added them. If the callable raises an [Exception](https://docs.python.org/3/builtins/exceptions.html#Exception) subclass, it will be logged and ignored. If the callable raises a [BaseException](https://docs.python.org/3/builtins/exceptions.html#BaseException) subclass, the behavior is undefined.

If the future has already completed or been cancelled, fn will be called immediately.

The following Future methods are meant for use in unit tests and Executor implementations.   set_running_or_notify_cancel()

This method should only be called by Executor implementations before executing the work associated with the Future and by unit tests.

If the method returns False then the Future was cancelled, i.e. Future.cancel() was called and returned True. Any threads waiting on the Future completing (i.e. through as_completed() or wait()) will be woken up.

If the method returns True then the Future was not cancelled and has been put in the running state, i.e. calls to Future.running() will return True.

This method can only be called once and cannot be called after Future.set_result() or Future.set_exception() have been called.    set_result(result)

Sets the result of the work associated with the Future to result.

This method should only be used by Executor implementations and unit tests.

## Future Objects (cont. 2)

Changed in version 3.8: This method raises concurrent.futures.InvalidStateError if the Future is already done.     set_exception(exception)

Sets the result of the work associated with the Future to the [Exception](https://docs.python.org/3/builtins/exceptions.html#Exception) exception.

This method should only be used by Executor implementations and unit tests.

Changed in version 3.8: This method raises concurrent.futures.InvalidStateError if the Future is already done.

## Module Functions   concurrent.futures.wait(fs, timeout=None, return_when=ALL_COMPLETED)

Wait for the Future instances (possibly created by different Executor instances) given by fs to complete. Duplicate futures given to fs are removed and will be returned only once. Returns a named 2-tuple of sets. The first set, named done, contains the futures that completed (finished or cancelled futures) before the wait completed. The second set, named not_done, contains the futures that did not complete (pending or running futures).

timeout can be used to control the maximum number of seconds to wait before returning. timeout can be an int or float. If timeout is not specified or None, there is no limit to the wait time.

return_when indicates when this function should return. It must be one of the following constants:

|  Constant |   Description |
|   concurrent.futures.FIRST_COMPLETED   |   The function will return when any future finishes or is cancelled. |
|   concurrent.futures.FIRST_EXCEPTION   |   The function will return when any future finishes by raising an exception. If no future raises an exception then it is equivalent to ALL_COMPLETED. |
|   concurrent.futures.ALL_COMPLETED   |   The function will return when all futures finish or are cancelled. |        concurrent.futures.as_completed(fs, timeout=None)
