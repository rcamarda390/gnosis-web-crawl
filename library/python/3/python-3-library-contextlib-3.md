---
title: "contextlib — Utilities for with-statement contexts: Utilities (cont. 4)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/contextlib.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use contextlib — Utilities for with-statement contexts: Utilities (cont. 4)."
relates_to:
  - by-subject/python/3/python-3-library-contextlib.md
  - by-subject/python/3/python-3-library-contextlib-2.md
  - by-subject/python/3/python-3-library-contextlib-4.md
---

# contextlib — Utilities for with-statement contexts

> Source: https://docs.python.org/3/library/contextlib.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use contextlib — Utilities for with-statement contexts: Utilities (cont. 4).

## Utilities (cont. 4)

Return an async context manager that calls the aclose() method of thing upon completion of the block. This is basically equivalent to:

```
from contextlib import asynccontextmanager

@asynccontextmanager
async def aclosing(thing):
    try:
        yield thing
    finally:
        await thing.aclose()

```

Significantly, aclosing() supports deterministic cleanup of async generators when they happen to exit early by [break](https://docs.python.org/3/reference/simple_stmts.html#break) or an exception. For example:

```
from contextlib import aclosing

async with aclosing(my_generator()) as values:
    async for value in values:
        if value == 42:
            break

```

This pattern ensures that the generator’s async exit code is executed in the same context as its iterations (so that exceptions and context variables work as expected, and the exit code isn’t run after the lifetime of some task it depends on).

Added in version 3.10.     contextlib.nullcontext(enter_result=None)

Return a context manager that returns enter_result from [__enter__()](https://docs.python.org/3/reference/datamodel.html#object.__enter__), but otherwise does nothing. It is intended to be used as a stand-in for an optional context manager, for example:

```
def myfunction(arg, ignore_exceptions=False):
    if ignore_exceptions:
        # Use suppress to ignore all exceptions.
        cm = contextlib.suppress(Exception)
    else:
        # Do not ignore any exceptions, cm has no effect.
        cm = contextlib.nullcontext()
    with cm:
        # Do something

```

An example using enter_result:

```
def process_file(file_or_path):
    if isinstance(file_or_path, str):
        # If string, open file
        cm = open(file_or_path)
    else:
        # Caller is responsible for closing file
        cm = nullcontext(file_or_path)

    with cm as file:
        # Perform processing on the file

```

It can also be used as a stand-in for [asynchronous context managers](https://docs.python.org/3/reference/datamodel.html#async-context-managers):

## Utilities (cont. 5)

```
async def send_http(session=None):
    if not session:
        # If no http session, create it with aiohttp
        cm = aiohttp.ClientSession()
    else:
        # Caller is responsible for closing the session
        cm = nullcontext(session)

    async with cm as session:
        # Send http requests with session

```

Added in version 3.7.

Changed in version 3.10: [asynchronous context manager](https://docs.python.org/3/glossary.html#term-asynchronous-context-manager) support was added.     contextlib.suppress(*exceptions)

Return a context manager that suppresses any of the specified exceptions if they occur in the body of a with statement and then resumes execution with the first statement following the end of the with statement.

As with any other mechanism that completely suppresses exceptions, this context manager should be used only to cover very specific errors where silently continuing with program execution is known to be the right thing to do.

For example:

```
from contextlib import suppress

with suppress(FileNotFoundError):
    os.remove('somefile.tmp')

with suppress(FileNotFoundError):
    os.remove('someotherfile.tmp')

```

This code is equivalent to:

```
try:
    os.remove('somefile.tmp')
except FileNotFoundError:
    pass

try:
    os.remove('someotherfile.tmp')
except FileNotFoundError:
    pass

```

This context manager is reentrant.

If the code within the with block raises a [BaseExceptionGroup](https://docs.python.org/3/builtins/exceptions.html#BaseExceptionGroup), suppressed exceptions are removed from the group. Any exceptions of the group which are not suppressed are re-raised in a new group which is created using the original group’s [derive()](https://docs.python.org/3/builtins/exceptions.html#BaseExceptionGroup.derive) method.

Added in version 3.4.

Changed in version 3.12: suppress now supports suppressing exceptions raised as part of a [BaseExceptionGroup](https://docs.python.org/3/builtins/exceptions.html#BaseExceptionGroup).     contextlib.redirect_stdout(new_target)
