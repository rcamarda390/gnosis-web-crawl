---
title: "unittest — Unit testing framework: Test cases   class unittest.TestCase(methodName='runTest') (cont. 16)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/unittest.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use unittest — Unit testing framework: Test cases   class unittest.TestCase(methodName='runTest') (cont. 16)."
relates_to:
  - by-subject/python/3/python-3-library-unittest.md
  - by-subject/python/3/python-3-library-unittest-16.md
  - by-subject/python/3/python-3-library-unittest-18.md
---

# unittest — Unit testing framework

> Source: https://docs.python.org/3/library/unittest.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use unittest — Unit testing framework: Test cases   class unittest.TestCase(methodName='runTest') (cont. 16).

## Test cases   class unittest.TestCase(methodName='runTest') (cont. 16)

Add a function to be called after tearDown() to cleanup resources used during the test. Functions will be called in reverse order to the order they are added (LIFO). They are called with any arguments and keyword arguments passed into addCleanup() when they are added.

If setUp() fails, meaning that tearDown() is not called, then any cleanup functions added will still be called.

Added in version 3.1.     enterContext(cm)

Enter the supplied [context manager](https://docs.python.org/3/glossary.html#term-context-manager). If successful, also add its [__exit__()](https://docs.python.org/3/reference/datamodel.html#object.__exit__) method as a cleanup function by addCleanup() and return the result of the [__enter__()](https://docs.python.org/3/reference/datamodel.html#object.__enter__) method.

Added in version 3.11.     doCleanups()

This method is called unconditionally after tearDown(), or after setUp() if setUp() raises an exception.

It is responsible for calling all the cleanup functions added by addCleanup(). If you need cleanup functions to be called prior to tearDown() then you can call doCleanups() yourself.

doCleanups() pops methods off the stack of cleanup functions one at a time, so it can be called at any time.

Added in version 3.1.     classmethod addClassCleanup(function, /, *args, **kwargs)

Add a function to be called after tearDownClass() to cleanup resources used during the test class. Functions will be called in reverse order to the order they are added (LIFO). They are called with any arguments and keyword arguments passed into addClassCleanup() when they are added.

## Test cases   class unittest.TestCase(methodName='runTest') (cont. 17)

If setUpClass() fails, meaning that tearDownClass() is not called, then any cleanup functions added will still be called.

Added in version 3.8.     classmethod enterClassContext(cm)

Enter the supplied [context manager](https://docs.python.org/3/glossary.html#term-context-manager). If successful, also add its [__exit__()](https://docs.python.org/3/reference/datamodel.html#object.__exit__) method as a cleanup function by addClassCleanup() and return the result of the [__enter__()](https://docs.python.org/3/reference/datamodel.html#object.__enter__) method.

Added in version 3.11.     classmethod doClassCleanups()

This method is called unconditionally after tearDownClass(), or after setUpClass() if setUpClass() raises an exception.

It is responsible for calling all the cleanup functions added by addClassCleanup(). If you need cleanup functions to be called prior to tearDownClass() then you can call doClassCleanups() yourself.

doClassCleanups() pops methods off the stack of cleanup functions one at a time, so it can be called at any time.

Added in version 3.8.      class unittest.IsolatedAsyncioTestCase(methodName='runTest')

This class provides an API similar to TestCase and also accepts coroutines as test functions.

Added in version 3.8.    loop_factory

The loop_factory passed to [asyncio.Runner](https://docs.python.org/3/library/asyncio-runner.html#asyncio.Runner). Override in subclasses with [asyncio.EventLoop](https://docs.python.org/3/library/asyncio-eventloop.html#asyncio.EventLoop) to avoid using the asyncio policy system.

Added in version 3.13.     async asyncSetUp()
