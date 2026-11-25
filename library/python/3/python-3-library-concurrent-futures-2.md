---
title: "concurrent.futures — Launching parallel tasks: Executor Objects   class concurrent.futures.Executor (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/concurrent.futures.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use concurrent.futures — Launching parallel tasks: Executor Objects   class concurrent.futures.Executor (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-library-concurrent-futures.md
  - by-subject/python/3/python-3-library-concurrent-futures-3.md
---

# concurrent.futures — Launching parallel tasks

> Source: https://docs.python.org/3/library/concurrent.futures.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use concurrent.futures — Launching parallel tasks: Executor Objects   class concurrent.futures.Executor (cont. 1).

## Executor Objects   class concurrent.futures.Executor (cont. 1)

When using ProcessPoolExecutor, this method chops iterables into a number of chunks which it submits to the pool as separate tasks. The (approximate) size of these chunks can be specified by setting chunksize to a positive integer. For very long iterables, using a large value for chunksize can significantly improve performance compared to the default size of 1. With ThreadPoolExecutor and InterpreterPoolExecutor, chunksize has no effect.

Changed in version 3.5: Added the chunksize parameter.

Changed in version 3.14: Added the buffersize parameter.     shutdown(wait=True, *, cancel_futures=False)

Signal the executor that it should free any resources that it is using when the currently pending futures are done executing. Calls to Executor.submit() and Executor.map() made after shutdown will raise [RuntimeError](https://docs.python.org/3/builtins/exceptions.html#RuntimeError).

If wait is True then this method will not return until all the pending futures are done executing and the resources associated with the executor have been freed. If wait is False then this method will return immediately and the resources associated with the executor will be freed when all pending futures are done executing. Regardless of the value of wait, the entire Python program will not exit until all pending futures are done executing.

If cancel_futures is True, this method will cancel all pending futures that the executor has not started running. Any futures that are completed or running won’t be cancelled, regardless of the value of cancel_futures.

If both cancel_futures and wait are True, all futures that the executor has started running will be completed prior to this method returning. The remaining futures are cancelled.

## Executor Objects   class concurrent.futures.Executor (cont. 2)

You can avoid having to call this method explicitly if you use the executor as a [context manager](https://docs.python.org/3/glossary.html#term-context-manager) via the [with](https://docs.python.org/3/reference/compound_stmts.html#with) statement, which will shutdown the Executor (waiting as if Executor.shutdown() were called with wait set to True):

```
import shutil
with ThreadPoolExecutor(max_workers=4) as e:
    e.submit(shutil.copy, 'src1.txt', 'dest1.txt')
    e.submit(shutil.copy, 'src2.txt', 'dest2.txt')
    e.submit(shutil.copy, 'src3.txt', 'dest3.txt')
    e.submit(shutil.copy, 'src4.txt', 'dest4.txt')

```

Changed in version 3.9: Added the cancel_futures parameter.
