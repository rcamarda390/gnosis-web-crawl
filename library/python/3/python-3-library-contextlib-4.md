---
title: "contextlib — Utilities for with-statement contexts: Utilities (cont. 6)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/contextlib.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use contextlib — Utilities for with-statement contexts: Utilities (cont. 6)."
relates_to:
  - by-subject/python/3/python-3-library-contextlib.md
  - by-subject/python/3/python-3-library-contextlib-3.md
  - by-subject/python/3/python-3-library-contextlib-5.md
---

# contextlib — Utilities for with-statement contexts

> Source: https://docs.python.org/3/library/contextlib.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use contextlib — Utilities for with-statement contexts: Utilities (cont. 6).

## Utilities (cont. 6)

Context manager for temporarily redirecting [sys.stdout](by-subject/python/3/python-3-library-sys.md) to another [file object](https://docs.python.org/3/glossary.html#term-file-object).

This tool adds flexibility to existing functions or classes whose output is hardwired to [sys.stdout](by-subject/python/3/python-3-library-sys.md).

For example, the output of [help()](https://docs.python.org/3/builtins/functions.html#help) normally is sent to sys.stdout. You can capture that output in a string by redirecting the output to an [io.StringIO](by-subject/python/3/python-3-library-io.md) object. The replacement stream is returned from the [__enter__()](https://docs.python.org/3/reference/datamodel.html#object.__enter__) method and so is available as the target of the [with](https://docs.python.org/3/reference/compound_stmts.html#with) statement:

```
with redirect_stdout(io.StringIO()) as f:
    help(pow)
s = f.getvalue()

```

To send the output of [help()](https://docs.python.org/3/builtins/functions.html#help) to a file on disk, redirect the output to a regular file:

```
with open('help.txt', 'w') as f:
    with redirect_stdout(f):
        help(pow)

```

To send the output of [help()](https://docs.python.org/3/builtins/functions.html#help) to sys.stderr:

```
with redirect_stdout(sys.stderr):
    help(pow)

```

Note that the global side effect on [sys.stdout](by-subject/python/3/python-3-library-sys.md) means that this context manager is not suitable for use in library code and most threaded applications. It also has no effect on the output of subprocesses. However, it is still a useful approach for many utility scripts.

This context manager is reentrant.

Added in version 3.4.     contextlib.redirect_stderr(new_target)

Similar to redirect_stdout() but redirecting the global [sys.stderr](by-subject/python/3/python-3-library-sys.md) to another [file object](https://docs.python.org/3/glossary.html#term-file-object).

This context manager is reentrant.

Added in version 3.5.     contextlib.chdir(path)

## Utilities (cont. 7)

Non parallel-safe context manager to change the current working directory. As this changes a global state, the working directory, it is not suitable for use in most threaded or async contexts. It is also not suitable for most non-linear code execution, like generators, where the program execution is temporarily relinquished – unless explicitly desired, you should not yield when this context manager is active.

This is a simple wrapper around [chdir()](by-subject/python/3/python-3-library-os.md), it changes the current working directory upon entering and restores the old one on exit.

This context manager is reentrant.

Added in version 3.11.     class contextlib.ContextDecorator

A base class that enables a context manager to also be used as a decorator.

Context managers inheriting from ContextDecorator have to implement [__enter__()](https://docs.python.org/3/reference/datamodel.html#object.__enter__) and [__exit__()](https://docs.python.org/3/reference/datamodel.html#object.__exit__) as normal. __exit__ retains its optional exception handling even when used as a decorator.

ContextDecorator is used by @contextmanager, so you get this functionality automatically.

Example of ContextDecorator:

```
from contextlib import ContextDecorator

class mycontext(ContextDecorator):
    def __enter__(self):
        print('Starting')
        return self

    def __exit__(self, *exc):
        print('Finishing')
        return False

```

The class can then be used like this:

```
>>> @mycontext()
... def function():
...     print('The bit in the middle')
...
>>> function()
Starting
The bit in the middle
Finishing

>>> with mycontext():
...     print('The bit in the middle')
...
Starting
The bit in the middle
Finishing

```

This change is just syntactic sugar for any construct of the following form:

```
def f():
    with cm():
        # Do stuff

```

ContextDecorator lets you instead write:

```
@cm()
def f():
    # Do stuff

```
