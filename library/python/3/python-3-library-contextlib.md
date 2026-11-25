---
title: "contextlib — Utilities for with-statement contexts"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/contextlib.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use contextlib — Utilities for with-statement contexts."
relates_to:
  - by-subject/python/3/python-3-library-contextlib-2.md
---

# contextlib — Utilities for with-statement contexts

> Source: https://docs.python.org/3/library/contextlib.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use contextlib — Utilities for with-statement contexts.

Source code: [Lib/contextlib.py](https://github.com/python/cpython/tree/3.15/Lib/contextlib.py)

This module provides utilities for common tasks involving the [with](https://docs.python.org/3/reference/compound_stmts.html#with) statement. For more information see also [Context Manager Types](https://docs.python.org/3/builtins/stdtypes.html#typecontextmanager) and [With Statement Context Managers](https://docs.python.org/3/reference/datamodel.html#context-managers).

## Utilities

Functions and classes provided:   class contextlib.AbstractContextManager

An [abstract base class](https://docs.python.org/3/glossary.html#term-abstract-base-class) for classes that implement [__enter__()](https://docs.python.org/3/reference/datamodel.html#object.__enter__) and [__exit__()](https://docs.python.org/3/reference/datamodel.html#object.__exit__). A default implementation for __enter__() is provided which returns self while __exit__() is an abstract method which by default returns None. See also the definition of [Context Manager Types](https://docs.python.org/3/builtins/stdtypes.html#typecontextmanager).

Added in version 3.6.     class contextlib.AbstractAsyncContextManager

An [abstract base class](https://docs.python.org/3/glossary.html#term-abstract-base-class) for classes that implement [__aenter__()](https://docs.python.org/3/reference/datamodel.html#object.__aenter__) and [__aexit__()](https://docs.python.org/3/reference/datamodel.html#object.__aexit__). A default implementation for __aenter__() is provided which returns self while __aexit__() is an abstract method which by default returns None. See also the definition of [Asynchronous Context Managers](https://docs.python.org/3/reference/datamodel.html#async-context-managers).

Added in version 3.7.     @contextlib.contextmanager

This function is a [decorator](https://docs.python.org/3/glossary.html#term-decorator) that can be used to define a factory function for [with](https://docs.python.org/3/reference/compound_stmts.html#with) statement context managers, without needing to create a class or separate [__enter__()](https://docs.python.org/3/reference/datamodel.html#object.__enter__) and [__exit__()](https://docs.python.org/3/reference/datamodel.html#object.__exit__) methods.

While many objects natively support use in with statements, sometimes a resource needs to be managed that isn’t a context manager in its own right, and doesn’t implement a close() method for use with contextlib.closing.

An abstract example would be the following to ensure correct resource management:

## Utilities (cont. 1)

```
from contextlib import contextmanager

@contextmanager
def managed_resource(*args, **kwds):
    # Code to acquire resource, e.g.:
    resource = acquire_resource(*args, **kwds)
    try:
        yield resource
    finally:
        # Code to release resource, e.g.:
        release_resource(resource)

```

The function can then be used like this:

```
>>> with managed_resource(timeout=3600) as resource:
...     # Resource is released at the end of this block,
...     # even if code in the block raises an exception

```

The function being decorated must return a [generator](https://docs.python.org/3/glossary.html#term-generator)-iterator when called. This iterator must yield exactly one value, which will be bound to the targets in the [with](https://docs.python.org/3/reference/compound_stmts.html#with) statement’s as clause, if any.

At the point where the generator yields, the block nested in the [with](https://docs.python.org/3/reference/compound_stmts.html#with) statement is executed. The generator is then resumed after the block is exited. If an unhandled exception occurs in the block, it is reraised inside the generator at the point where the yield occurred. Thus, you can use a [try](https://docs.python.org/3/reference/compound_stmts.html#try)…[except](https://docs.python.org/3/reference/compound_stmts.html#except)…[finally](https://docs.python.org/3/reference/compound_stmts.html#finally) statement to trap the error (if any), or ensure that some cleanup takes place. If an exception is trapped merely in order to log it or to perform some action (rather than to suppress it entirely), the generator must reraise that exception. Otherwise the generator context manager will indicate to the with statement that the exception has been handled, and execution will resume with the statement immediately following the with statement.
