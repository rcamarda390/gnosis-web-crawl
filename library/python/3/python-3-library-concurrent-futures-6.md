---
title: "concurrent.futures — Launching parallel tasks: ProcessPoolExecutor (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/concurrent.futures.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use concurrent.futures — Launching parallel tasks: ProcessPoolExecutor (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-library-concurrent-futures.md
  - by-subject/python/3/python-3-library-concurrent-futures-5.md
  - by-subject/python/3/python-3-library-concurrent-futures-7.md
---

# concurrent.futures — Launching parallel tasks

> Source: https://docs.python.org/3/library/concurrent.futures.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use concurrent.futures — Launching parallel tasks: ProcessPoolExecutor (cont. 1).

## ProcessPoolExecutor (cont. 1)

An Executor subclass that executes calls asynchronously using a pool of at most max_workers processes. If max_workers is None or not given, it will default to [os.process_cpu_count()](by-subject/python/3/python-3-library-os.md). If max_workers is less than or equal to 0, then a [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) will be raised. On Windows, max_workers must be less than or equal to 61. If it is not then ValueError will be raised. If max_workers is None, then the default chosen will be at most 61, even if more processors are available. mp_context can be a [multiprocessing](https://docs.python.org/3/library/multiprocessing.html#module-multiprocessing) context or None. It will be used to launch the workers. If mp_context is None or not given, the default multiprocessing context is used. See [Contexts and start methods](https://docs.python.org/3/library/multiprocessing.html#multiprocessing-start-methods).

initializer is an optional callable that is called at the start of each worker process; initargs is a tuple of arguments passed to the initializer. Should initializer raise an exception, all currently pending jobs will raise a BrokenProcessPool, as well as any attempt to submit more jobs to the pool.

max_tasks_per_child is an optional argument that specifies the maximum number of tasks a single process can execute before it will exit and be replaced with a fresh worker process. By default max_tasks_per_child is None which means worker processes will live as long as the pool. When a max is specified, the “spawn” multiprocessing start method will be used by default in absence of a mp_context parameter. This feature is incompatible with the “fork” start method.

Changed in version 3.3: When one of the worker processes terminates abruptly, a BrokenProcessPool error is now raised. Previously, behaviour was undefined but operations on the executor or its futures would often freeze or deadlock.

## ProcessPoolExecutor (cont. 2)

Changed in version 3.7: The mp_context argument was added to allow users to control the start_method for worker processes created by the pool.

Added the initializer and initargs arguments.

Changed in version 3.11: The max_tasks_per_child argument was added to allow users to control the lifetime of workers in the pool.

Changed in version 3.12: On POSIX systems, if your application has multiple threads and the [multiprocessing](https://docs.python.org/3/library/multiprocessing.html#module-multiprocessing) context uses the "fork" start method: The [os.fork()](by-subject/python/3/python-3-library-os.md) function called internally to spawn workers may raise a [DeprecationWarning](https://docs.python.org/3/builtins/exceptions.html#DeprecationWarning). Pass a mp_context configured to use a different start method. See the os.fork() documentation for further explanation.

Changed in version 3.13: max_workers uses [os.process_cpu_count()](by-subject/python/3/python-3-library-os.md) by default, instead of [os.cpu_count()](by-subject/python/3/python-3-library-os.md).

Changed in version 3.14: The default process start method (see [Contexts and start methods](https://docs.python.org/3/library/multiprocessing.html#multiprocessing-start-methods)) changed away from fork. If you require the fork start method for ProcessPoolExecutor you must explicitly pass mp_context=multiprocessing.get_context("fork").

Changed in version 3.15: Fixed a deadlock ([gh-115634](https://github.com/python/cpython/issues/115634)) where the executor could hang after a worker process exited upon reaching its max_tasks_per_child limit while tasks remained queued.    terminate_workers()

Attempt to terminate all living worker processes immediately by calling [Process.terminate](https://docs.python.org/3/library/multiprocessing.html#multiprocessing.Process.terminate) on each of them. Internally, it will also call Executor.shutdown() to ensure that all other resources associated with the executor are freed.

After calling this method the caller should no longer submit tasks to the executor.

Added in version 3.14.     kill_workers()
