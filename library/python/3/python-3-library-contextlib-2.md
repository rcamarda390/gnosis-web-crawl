---
title: "contextlib — Utilities for with-statement contexts: Utilities (cont. 2)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/contextlib.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use contextlib — Utilities for with-statement contexts: Utilities (cont. 2)."
relates_to:
  - by-subject/python/3/python-3-library-contextlib.md
  - by-subject/python/3/python-3-library-contextlib-3.md
---

# contextlib — Utilities for with-statement contexts

> Source: https://docs.python.org/3/library/contextlib.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use contextlib — Utilities for with-statement contexts: Utilities (cont. 2).

## Utilities (cont. 2)

@contextmanager uses ContextDecorator so the context managers it creates can be used as decorators as well as in [with](https://docs.python.org/3/reference/compound_stmts.html#with) statements. When used as a decorator, a new generator instance is implicitly created on each function call (this allows the otherwise “one-shot” context managers created by @contextmanager to meet the requirement that context managers support multiple invocations in order to be used as decorators).

Changed in version 3.2: Use of ContextDecorator.     @contextlib.asynccontextmanager

Similar to @contextmanager, but creates an [asynchronous context manager](https://docs.python.org/3/reference/datamodel.html#async-context-managers).

This function is a [decorator](https://docs.python.org/3/glossary.html#term-decorator) that can be used to define a factory function for [async with](https://docs.python.org/3/reference/compound_stmts.html#async-with) statement asynchronous context managers, without needing to create a class or separate [__aenter__()](https://docs.python.org/3/reference/datamodel.html#object.__aenter__) and [__aexit__()](https://docs.python.org/3/reference/datamodel.html#object.__aexit__) methods. It must be applied to an [asynchronous generator](https://docs.python.org/3/glossary.html#term-asynchronous-generator) function.

A simple example:

```
from contextlib import asynccontextmanager

@asynccontextmanager
async def get_connection():
    conn = await acquire_db_connection()
    try:
        yield conn
    finally:
        await release_db_connection(conn)

async def get_all_users():
    async with get_connection() as conn:
        return conn.query('SELECT ...')

```

Added in version 3.7.

Context managers defined with @asynccontextmanager can be used either as decorators or with [async with](https://docs.python.org/3/reference/compound_stmts.html#async-with) statements:

## Utilities (cont. 3)

```
import time
from contextlib import asynccontextmanager

@asynccontextmanager
async def timeit():
    now = time.monotonic()
    try:
        yield
    finally:
        print(f'it took {time.monotonic() - now}s to run')

@timeit()
async def main():
    # ... async code ...

```

When used as a decorator, a new generator instance is implicitly created on each function call. This allows the otherwise “one-shot” context managers created by @asynccontextmanager to meet the requirement that context managers support multiple invocations in order to be used as decorators.

Changed in version 3.10: Async context managers created with @asynccontextmanager can be used as decorators.     contextlib.closing(thing)

Return a context manager that closes thing upon completion of the block. This is basically equivalent to:

```
from contextlib import contextmanager

@contextmanager
def closing(thing):
    try:
        yield thing
    finally:
        thing.close()

```

And lets you write code like this:

```
from contextlib import closing
from urllib.request import urlopen

with closing(urlopen('https://www.python.org')) as page:
    for line in page:
        print(line)

```

without needing to explicitly close page. Even if an error occurs, page.close() will be called when the [with](https://docs.python.org/3/reference/compound_stmts.html#with) block is exited.

Note

Most types managing resources support the [context manager](https://docs.python.org/3/glossary.html#term-context-manager) protocol, which closes thing on leaving the [with](https://docs.python.org/3/reference/compound_stmts.html#with) statement. As such, closing() is most useful for third party types that don’t support context managers. This example is purely for illustration purposes, as [urlopen()](by-subject/python/3/python-3-library-urllib-request.md) would normally be used in a context manager.     contextlib.aclosing(thing)
