---
title: "contextlib — Utilities for with-statement contexts: Utilities (cont. 8)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/contextlib.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use contextlib — Utilities for with-statement contexts: Utilities (cont. 8)."
relates_to:
  - by-subject/python/3/python-3-library-contextlib.md
  - by-subject/python/3/python-3-library-contextlib-4.md
  - by-subject/python/3/python-3-library-contextlib-6.md
---

# contextlib — Utilities for with-statement contexts

> Source: https://docs.python.org/3/library/contextlib.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use contextlib — Utilities for with-statement contexts: Utilities (cont. 8).

## Utilities (cont. 8)

It makes it clear that the cm applies to the whole function, rather than just a piece of it (and saving an indentation level is nice, too).

Existing context managers that already have a base class can be extended by using ContextDecorator as a mixin class:

```
from contextlib import ContextDecorator

class mycontext(ContextBaseClass, ContextDecorator):
    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False

```

Note

As the decorated function must be able to be called multiple times, the underlying context manager must support use in multiple [with](https://docs.python.org/3/reference/compound_stmts.html#with) statements. If this is not the case, then the original construct with the explicit with statement inside the function should be used.

When the decorated callable is a generator function, coroutine function, or asynchronous generator function, the returned wrapper is of the same kind and keeps the context manager open for the lifetime of the iteration or await rather than only for the call that creates the generator or coroutine object. Wrapped generators and asynchronous generators are explicitly closed when iteration ends, as if by closing() or aclosing().

Note

For asynchronous generators the wrapper re-yields each value with async for; values sent with [asend()](https://docs.python.org/3/builtins/stdtypes.html#agen.asend) and exceptions thrown with [athrow()](https://docs.python.org/3/builtins/stdtypes.html#agen.athrow) are not forwarded to the wrapped generator.

Added in version 3.2.

Changed in version 3.15: Decorating a generator function, coroutine function, or asynchronous generator function now keeps the context manager open across iteration or await. Previously the context manager exited as soon as the generator or coroutine object was created.     class contextlib.AsyncContextDecorator

## Utilities (cont. 9)

Similar to ContextDecorator, but the context manager is entered and exited with [async with](https://docs.python.org/3/reference/compound_stmts.html#async-with). Decorate coroutine functions and asynchronous generator functions with this class; the returned wrapper is of the same kind.

Note

Synchronous functions and generators are accepted, but the wrapper is always asynchronous, so the decorated callable must then be awaited or iterated with async for. If that change of calling convention is not intended, use ContextDecorator instead.

Example of AsyncContextDecorator:

```
from asyncio import run
from contextlib import AsyncContextDecorator

class mycontext(AsyncContextDecorator):
    async def __aenter__(self):
        print('Starting')
        return self

    async def __aexit__(self, *exc):
        print('Finishing')
        return False

```

The class can then be used like this:

```
>>> @mycontext()
... async def function():
...     print('The bit in the middle')
...
>>> run(function())
Starting
The bit in the middle
Finishing

>>> async def function():
...    async with mycontext():
...         print('The bit in the middle')
...
>>> run(function())
Starting
The bit in the middle
Finishing

```

Added in version 3.10.

Changed in version 3.15: Decorating an asynchronous generator function now keeps the context manager open across iteration. Previously the context manager exited as soon as the generator object was created. Synchronous functions and synchronous generator functions are also now accepted, with an asynchronous wrapper returned.     class contextlib.ExitStack

A context manager that is designed to make it easy to programmatically combine other context managers and cleanup functions, especially those that are optional or otherwise driven by input data.

For example, a set of files may easily be handled in a single with statement as follows:
