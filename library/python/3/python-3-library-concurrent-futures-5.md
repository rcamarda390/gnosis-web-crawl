---
title: "concurrent.futures — Launching parallel tasks: InterpreterPoolExecutor (cont. 2)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/concurrent.futures.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use concurrent.futures — Launching parallel tasks: InterpreterPoolExecutor (cont. 2)."
relates_to:
  - by-subject/python/3/python-3-library-concurrent-futures.md
  - by-subject/python/3/python-3-library-concurrent-futures-4.md
  - by-subject/python/3/python-3-library-concurrent-futures-6.md
---

# concurrent.futures — Launching parallel tasks

> Source: https://docs.python.org/3/library/concurrent.futures.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use concurrent.futures — Launching parallel tasks: InterpreterPoolExecutor (cont. 2).

## InterpreterPoolExecutor (cont. 2)

A ThreadPoolExecutor subclass that executes calls asynchronously using a pool of at most max_workers threads. Each thread runs tasks in its own interpreter. The worker interpreters are isolated from each other, which means each has its own runtime state and that they can’t share any mutable objects or other data. Each interpreter has its own [Global Interpreter Lock](https://docs.python.org/3/glossary.html#term-global-interpreter-lock), which means code run with this executor has true multi-core parallelism.

The optional initializer and initargs arguments have the same meaning as for ThreadPoolExecutor: the initializer is run when each worker is created, though in this case it is run in the worker’s interpreter. The executor serializes the initializer and initargs using [pickle](https://docs.python.org/3/library/pickle.html#module-pickle) when sending them to the worker’s interpreter.

Note

The executor may replace uncaught exceptions from initializer with [ExecutionFailed](https://docs.python.org/3/library/concurrent.interpreters.html#concurrent.interpreters.ExecutionFailed).

Other caveats from parent ThreadPoolExecutor apply here.

submit() and map() work like normal, except the worker serializes the callable and arguments using [pickle](https://docs.python.org/3/library/pickle.html#module-pickle) when sending them to its interpreter. The worker likewise serializes the return value when sending it back.

When a worker’s current task raises an uncaught exception, the worker always tries to preserve the exception as-is. If that is successful then it also sets the __cause__ to a corresponding [ExecutionFailed](https://docs.python.org/3/library/concurrent.interpreters.html#concurrent.interpreters.ExecutionFailed) instance, which contains a summary of the original exception. In the uncommon case that the worker is not able to preserve the original as-is then it directly preserves the corresponding ExecutionFailed instance instead.

## ProcessPoolExecutor

The ProcessPoolExecutor class is an Executor subclass that uses a pool of processes to execute calls asynchronously. ProcessPoolExecutor uses the [multiprocessing](https://docs.python.org/3/library/multiprocessing.html#module-multiprocessing) module, which allows it to side-step the [Global Interpreter Lock](https://docs.python.org/3/glossary.html#term-global-interpreter-lock) but also means that only picklable objects can be executed and returned.

The __main__ module must be importable by worker subprocesses. This means that ProcessPoolExecutor will not work in the interactive interpreter.

Calling Executor or Future methods from a callable submitted to a ProcessPoolExecutor will result in deadlock.

Note that the restrictions on functions and arguments needing to picklable as per [multiprocessing.Process](https://docs.python.org/3/library/multiprocessing.html#multiprocessing.Process) apply when using submit() and map() on a ProcessPoolExecutor. A function defined in a REPL or a lambda should not be expected to work.   class concurrent.futures.ProcessPoolExecutor(max_workers=None, mp_context=None, initializer=None, initargs=(), max_tasks_per_child=None)
