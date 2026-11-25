---
title: "contextlib — Utilities for with-statement contexts: Utilities (cont. 12)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/contextlib.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use contextlib — Utilities for with-statement contexts: Utilities (cont. 12)."
relates_to:
  - by-subject/python/3/python-3-library-contextlib.md
  - by-subject/python/3/python-3-library-contextlib-6.md
  - by-subject/python/3/python-3-library-contextlib-8.md
---

# contextlib — Utilities for with-statement contexts

> Source: https://docs.python.org/3/library/contextlib.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use contextlib — Utilities for with-statement contexts: Utilities (cont. 12).

## Utilities (cont. 12)

Transfers the callback stack to a fresh ExitStack instance and returns it. No callbacks are invoked by this operation - instead, they will now be invoked when the new stack is closed (either explicitly or implicitly at the end of a [with](https://docs.python.org/3/reference/compound_stmts.html#with) statement).

For example, a group of files can be opened as an “all or nothing” operation as follows:

```
with ExitStack() as stack:
    files = [stack.enter_context(open(fname)) for fname in filenames]
    # Hold onto the close method, but don't call it yet.
    close_files = stack.pop_all().close
    # If opening any file fails, all previously opened files will be
    # closed automatically. If all files are opened successfully,
    # they will remain open even after the with statement ends.
    # close_files() can then be invoked explicitly to close them all.

```

     close()

Immediately unwinds the callback stack, invoking callbacks in the reverse order of registration. For any context managers and exit callbacks registered, the arguments passed in will indicate that no exception occurred.     class contextlib.AsyncExitStack

An [asynchronous context manager](https://docs.python.org/3/reference/datamodel.html#async-context-managers), similar to ExitStack, that supports combining both synchronous and asynchronous context managers, as well as having coroutines for cleanup logic.

The close() method is not implemented; aclose() must be used instead.   async enter_async_context(cm)

Similar to ExitStack.enter_context() but expects an asynchronous context manager.

Changed in version 3.11: Raises [TypeError](https://docs.python.org/3/builtins/exceptions.html#TypeError) instead of [AttributeError](https://docs.python.org/3/builtins/exceptions.html#AttributeError) if cm is not an asynchronous context manager.

Changed in version 3.15: Added support for arbitrary descriptors __aenter__() and __aexit__().     push_async_exit(exit)

## Utilities (cont. 13)

Similar to ExitStack.push() but expects either an asynchronous context manager or a coroutine function.

Changed in version 3.15: Added support for arbitrary descriptors __aexit__().     push_async_callback(callback, /, *args, **kwds)

Similar to ExitStack.callback() but expects a coroutine function.    async aclose()

Similar to ExitStack.close() but properly handles awaitables.

Continuing the example for @asynccontextmanager:

```
async with AsyncExitStack() as stack:
    connections = [await stack.enter_async_context(get_connection())
        for i in range(5)]
    # All opened connections will automatically be released at the end of
    # the async with statement, even if attempts to open a connection
    # later in the list raise an exception.

```

Added in version 3.7.

## Examples and Recipes

This section describes some examples and recipes for making effective use of the tools provided by contextlib.

## Supporting a variable number of context managers

The primary use case for ExitStack is the one given in the class documentation: supporting a variable number of context managers and other cleanup operations in a single [with](https://docs.python.org/3/reference/compound_stmts.html#with) statement. The variability may come from the number of context managers needed being driven by user input (such as opening a user specified collection of files), or from some of the context managers being optional:

```
with ExitStack() as stack:
    for resource in resources:
        stack.enter_context(resource)
    if need_special_resource():
        special = acquire_special_resource()
        stack.callback(release_special_resource, special)
    # Perform operations that use the acquired resources

```

As shown, ExitStack also makes it quite easy to use [with](https://docs.python.org/3/reference/compound_stmts.html#with) statements to manage arbitrary resources that don’t natively support the context management protocol.
