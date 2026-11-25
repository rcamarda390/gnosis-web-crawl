---
title: "contextlib — Utilities for with-statement contexts: Catching exceptions from __enter__ methods"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/contextlib.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use contextlib — Utilities for with-statement contexts: Catching exceptions from __enter__ methods."
relates_to:
  - by-subject/python/3/python-3-library-contextlib.md
  - by-subject/python/3/python-3-library-contextlib-7.md
  - by-subject/python/3/python-3-library-contextlib-9.md
---

# contextlib — Utilities for with-statement contexts

> Source: https://docs.python.org/3/library/contextlib.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use contextlib — Utilities for with-statement contexts: Catching exceptions from __enter__ methods.

## Catching exceptions from __enter__ methods

It is occasionally desirable to catch exceptions from an [__enter__()](https://docs.python.org/3/reference/datamodel.html#object.__enter__) method implementation, without inadvertently catching exceptions from the [with](https://docs.python.org/3/reference/compound_stmts.html#with) statement body or the context manager’s [__exit__()](https://docs.python.org/3/reference/datamodel.html#object.__exit__) method. By using ExitStack the steps in the context management protocol can be separated slightly in order to allow this:

```
stack = ExitStack()
try:
    x = stack.enter_context(cm)
except Exception:
    # handle __enter__ exception
else:
    with stack:
        # Handle normal case

```

Actually needing to do this is likely to indicate that the underlying API should be providing a direct resource management interface for use with [try](https://docs.python.org/3/reference/compound_stmts.html#try)/[except](https://docs.python.org/3/reference/compound_stmts.html#except)/[finally](https://docs.python.org/3/reference/compound_stmts.html#finally) statements, but not all APIs are well designed in that regard. When a context manager is the only resource management API provided, then ExitStack can make it easier to handle various situations that can’t be handled directly in a [with](https://docs.python.org/3/reference/compound_stmts.html#with) statement.

## Cleaning up in an __enter__ implementation

As noted in the documentation of ExitStack.push(), this method can be useful in cleaning up an already allocated resource if later steps in the [__enter__()](https://docs.python.org/3/reference/datamodel.html#object.__enter__) implementation fail.

Here’s an example of doing this for a context manager that accepts resource acquisition and release functions, along with an optional validation function, and maps them to the context management protocol:

```
from contextlib import contextmanager, AbstractContextManager, ExitStack

class ResourceManager(AbstractContextManager):

    def __init__(self, acquire_resource, release_resource, check_resource_ok=None):
        self.acquire_resource = acquire_resource
        self.release_resource = release_resource
        if check_resource_ok is None:
            def check_resource_ok(resource):
                return True
        self.check_resource_ok = check_resource_ok

    @contextmanager
    def _cleanup_on_error(self):
        with ExitStack() as stack:
            stack.push(self)
            yield
            # The validation check passed and didn't raise an exception
            # Accordingly, we want to keep the resource, and pass it
            # back to our caller
            stack.pop_all()

    def __enter__(self):
        resource = self.acquire_resource()
        with self._cleanup_on_error():
            if not self.check_resource_ok(resource):
                msg = "Failed validation for {!r}"
                raise RuntimeError(msg.format(resource))
        return resource

    def __exit__(self, *exc_details):
        # We don't need to duplicate any of our resource release logic
        self.release_resource()

```
