---
title: "unittest — Unit testing framework: setUpModule and tearDownModule"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/unittest.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use unittest — Unit testing framework: setUpModule and tearDownModule."
relates_to:
  - by-subject/python/3/python-3-library-unittest.md
  - by-subject/python/3/python-3-library-unittest-26.md
  - by-subject/python/3/python-3-library-unittest-28.md
---

# unittest — Unit testing framework

> Source: https://docs.python.org/3/library/unittest.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use unittest — Unit testing framework: setUpModule and tearDownModule.

## setUpModule and tearDownModule

These should be implemented as functions:

```
def setUpModule():
    createConnection()

def tearDownModule():
    closeConnection()

```

If an exception is raised in a setUpModule then none of the tests in the module will be run and the tearDownModule will not be run. If the exception is a SkipTest exception then the module will be reported as having been skipped instead of as an error.

To add cleanup code that must be run even in the case of an exception, use addModuleCleanup:   unittest.addModuleCleanup(function, /, *args, **kwargs)

Add a function to be called after tearDownModule() to cleanup resources used during the test class. Functions will be called in reverse order to the order they are added (LIFO). They are called with any arguments and keyword arguments passed into addModuleCleanup() when they are added.

If setUpModule() fails, meaning that tearDownModule() is not called, then any cleanup functions added will still be called.

Added in version 3.8.     unittest.enterModuleContext(cm)

Enter the supplied [context manager](https://docs.python.org/3/glossary.html#term-context-manager). If successful, also add its [__exit__()](https://docs.python.org/3/reference/datamodel.html#object.__exit__) method as a cleanup function by addModuleCleanup() and return the result of the [__enter__()](https://docs.python.org/3/reference/datamodel.html#object.__enter__) method.

Added in version 3.11.     unittest.doModuleCleanups()

This function is called unconditionally after tearDownModule(), or after setUpModule() if setUpModule() raises an exception.

It is responsible for calling all the cleanup functions added by addModuleCleanup(). If you need cleanup functions to be called prior to tearDownModule() then you can call doModuleCleanups() yourself.

## setUpModule and tearDownModule (cont. 1)

doModuleCleanups() pops methods off the stack of cleanup functions one at a time, so it can be called at any time.

Added in version 3.8.

## Signal Handling

Added in version 3.2.

The -c/--catch command-line option to unittest, along with the catchbreak parameter to unittest.main(), provide more friendly handling of control-C during a test run. With catch break behavior enabled control-C will allow the currently running test to complete, and the test run will then end and report all the results so far. A second control-c will raise a [KeyboardInterrupt](https://docs.python.org/3/builtins/exceptions.html#KeyboardInterrupt) in the usual way.

The control-c handling signal handler attempts to remain compatible with code or tests that install their own [signal.SIGINT](https://docs.python.org/3/library/signal.html#signal.SIGINT) handler. If the unittest handler is called but isn’t the installed signal.SIGINT handler, i.e. it has been replaced by the system under test and delegated to, then it calls the default handler. This will normally be the expected behavior by code that replaces an installed handler and delegates to it. For individual tests that need unittest control-c handling disabled the removeHandler() decorator can be used.

There are a few utility functions for framework authors to enable control-c handling functionality within test frameworks.   unittest.installHandler()

Install the control-c handler. When a [signal.SIGINT](https://docs.python.org/3/library/signal.html#signal.SIGINT) is received (usually in response to the user pressing control-c) all registered results have stop() called.    unittest.registerResult(result)

Register a TestResult object for control-c handling. Registering a result stores a weak reference to it, so it doesn’t prevent the result from being garbage collected.

Registering a TestResult object has no side-effects if control-c handling is not enabled, so test frameworks can unconditionally register all results they create independently of whether or not handling is enabled.    unittest.removeResult(result)
