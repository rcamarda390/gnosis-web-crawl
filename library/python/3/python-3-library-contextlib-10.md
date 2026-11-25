---
title: "contextlib — Utilities for with-statement contexts: Single use, reusable and reentrant context managers"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/contextlib.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use contextlib — Utilities for with-statement contexts: Single use, reusable and reentrant context managers."
relates_to:
  - by-subject/python/3/python-3-library-contextlib.md
  - by-subject/python/3/python-3-library-contextlib-9.md
  - by-subject/python/3/python-3-library-contextlib-11.md
---

# contextlib — Utilities for with-statement contexts

> Source: https://docs.python.org/3/library/contextlib.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use contextlib — Utilities for with-statement contexts: Single use, reusable and reentrant context managers.

## Single use, reusable and reentrant context managers

Most context managers are written in a way that means they can only be used effectively in a [with](https://docs.python.org/3/reference/compound_stmts.html#with) statement once. These single use context managers must be created afresh each time they’re used - attempting to use them a second time will trigger an exception or otherwise not work correctly.

This common limitation means that it is generally advisable to create context managers directly in the header of the [with](https://docs.python.org/3/reference/compound_stmts.html#with) statement where they are used (as shown in all of the usage examples above).

Files are an example of effectively single use context managers, since the first [with](https://docs.python.org/3/reference/compound_stmts.html#with) statement will close the file, preventing any further IO operations using that file object.

Context managers created using @contextmanager are also single use context managers, and will complain about the underlying generator failing to yield if an attempt is made to use them a second time:

```
>>> from contextlib import contextmanager
>>> @contextmanager
... def singleuse():
...     print("Before")
...     yield
...     print("After")
...
>>> cm = singleuse()
>>> with cm:
...     pass
...
Before
After
>>> with cm:
...     pass
...
Traceback (most recent call last):
    ...
RuntimeError: generator didn't yield

```

## Reentrant context managers

More sophisticated context managers may be “reentrant”. These context managers can not only be used in multiple [with](https://docs.python.org/3/reference/compound_stmts.html#with) statements, but may also be used inside a with statement that is already using the same context manager.

[threading.RLock](https://docs.python.org/3/library/threading.html#threading.RLock) is an example of a reentrant context manager, as are suppress(), redirect_stdout(), and chdir(). Here’s a very simple example of reentrant use:

```
>>> from contextlib import redirect_stdout
>>> from io import StringIO
>>> stream = StringIO()
>>> write_to_stream = redirect_stdout(stream)
>>> with write_to_stream:
...     print("This is written to the stream rather than stdout")
...     with write_to_stream:
...         print("This is also written to the stream")
...
>>> print("This is written directly to stdout")
This is written directly to stdout
>>> print(stream.getvalue())
This is written to the stream rather than stdout
This is also written to the stream

```

Real world examples of reentrancy are more likely to involve multiple functions calling each other and hence be far more complicated than this example.

Note also that being reentrant is not the same thing as being thread safe. redirect_stdout(), for example, is definitely not thread safe, as it makes a global modification to the system state by binding [sys.stdout](by-subject/python/3/python-3-library-sys.md) to a different stream.
