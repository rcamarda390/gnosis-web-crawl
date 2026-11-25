---
title: "concurrent.futures — Launching parallel tasks"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/concurrent.futures.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use concurrent.futures — Launching parallel tasks."
relates_to:
  - by-subject/python/3/python-3-library-concurrent-futures-2.md
---

# concurrent.futures — Launching parallel tasks

> Source: https://docs.python.org/3/library/concurrent.futures.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use concurrent.futures — Launching parallel tasks.

Added in version 3.2.

Source code: [Lib/concurrent/futures/thread.py](https://github.com/python/cpython/tree/3.15/Lib/concurrent/futures/thread.py), [Lib/concurrent/futures/process.py](https://github.com/python/cpython/tree/3.15/Lib/concurrent/futures/process.py), and [Lib/concurrent/futures/interpreter.py](https://github.com/python/cpython/tree/3.15/Lib/concurrent/futures/interpreter.py)

The concurrent.futures module provides a high-level interface for asynchronously executing callables.

The asynchronous execution can be performed with threads, using ThreadPoolExecutor or InterpreterPoolExecutor, or separate processes, using ProcessPoolExecutor. Each implements the same interface, which is defined by the abstract Executor class.

concurrent.futures.Future must not be confused with [asyncio.Future](https://docs.python.org/3/library/asyncio-future.html#asyncio.Future), which is designed for use with [asyncio](https://docs.python.org/3/library/asyncio.html#module-asyncio) tasks and coroutines. See the [asyncio’s Future](https://docs.python.org/3/library/asyncio-future.html) documentation for a detailed comparison of the two.

[Availability](https://docs.python.org/3/library/intro.html#availability): not WASI.

This module does not work or is not available on WebAssembly. See [WebAssembly platforms](https://docs.python.org/3/library/intro.html#wasm-availability) for more information.

## Executor Objects   class concurrent.futures.Executor

An abstract class that provides methods to execute calls asynchronously. It should not be used directly, but through its concrete subclasses.   submit(fn, /, *args, **kwargs)

Schedules the callable, fn, to be executed as fn(*args, **kwargs) and returns a Future object representing the execution of the callable.

```
with ThreadPoolExecutor(max_workers=1) as executor:
    future = executor.submit(pow, 323, 1235)
    print(future.result())

```

     map(fn, *iterables, timeout=None, chunksize=1, buffersize=None)

Similar to [map(fn, *iterables)](https://docs.python.org/3/builtins/functions.html#map) except:
- The iterables are collected immediately rather than lazily, unless a buffersize is specified to limit the number of submitted tasks whose results have not yet been yielded. If the buffer is full, iteration over the iterables pauses until a result is yielded from the buffer.
- fn is executed asynchronously and several calls to fn may be made concurrently.

The returned iterator raises a [TimeoutError](https://docs.python.org/3/builtins/exceptions.html#TimeoutError) if [__next__()](https://docs.python.org/3/builtins/stdtypes.html#iterator.__next__) is called and the result isn’t available after timeout seconds from the original call to Executor.map(). timeout can be an int or a float. If timeout is not specified or None, there is no limit to the wait time.

If a fn call raises an exception, then that exception will be raised when its value is retrieved from the iterator.
