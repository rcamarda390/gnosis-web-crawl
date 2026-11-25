---
title: "unittest — Unit testing framework: Test cases   class unittest.TestCase(methodName='runTest') (cont. 4)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/unittest.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use unittest — Unit testing framework: Test cases   class unittest.TestCase(methodName='runTest') (cont. 4)."
relates_to:
  - by-subject/python/3/python-3-library-unittest.md
  - by-subject/python/3/python-3-library-unittest-10.md
  - by-subject/python/3/python-3-library-unittest-12.md
---

# unittest — Unit testing framework

> Source: https://docs.python.org/3/library/unittest.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use unittest — Unit testing framework: Test cases   class unittest.TestCase(methodName='runTest') (cont. 4).

## Test cases   class unittest.TestCase(methodName='runTest') (cont. 4)

In addition, if first and second are the exact same type and one of list, tuple, dict, set, frozenset or str or any type that a subclass registers with addTypeEqualityFunc() the type-specific equality function will be called in order to generate a more useful default error message (see also the list of type-specific methods).

Changed in version 3.1: Added the automatic calling of type-specific equality function.

Changed in version 3.2: assertMultiLineEqual() added as the default type equality function for comparing strings.     assertNotEqual(first, second, msg=None)

Test that first and second are not equal. If the values do compare equal, the test will fail.    assertTrue(expr, msg=None)  assertFalse(expr, msg=None)

Test that expr is true (or false).

Note that this is equivalent to bool(expr) is True and not to expr is True (use assertIs(expr, True) for the latter). This method should also be avoided when more specific methods are available (e.g. assertEqual(a, b) instead of assertTrue(a == b)), because they provide a better error message in case of failure.    assertIs(first, second, msg=None)  assertIsNot(first, second, msg=None)

Test that first and second are (or are not) the same object.

Added in version 3.1.     assertIsNone(expr, msg=None)  assertIsNotNone(expr, msg=None)

Test that expr is (or is not) None.

Added in version 3.1.     assertIn(member, container, msg=None)  assertNotIn(member, container, msg=None)

Test that member is (or is not) in container.

Added in version 3.1.     assertIsInstance(obj, cls, msg=None)  assertNotIsInstance(obj, cls, msg=None)

Test that obj is (or is not) an instance of cls (which can be a class or a tuple of classes, as supported by [isinstance()](https://docs.python.org/3/builtins/functions.html#isinstance)). To check for the exact type, use assertIs(type(obj), cls).

## Test cases   class unittest.TestCase(methodName='runTest') (cont. 5)

Added in version 3.2.     assertIsSubclass(cls, superclass, msg=None)  assertNotIsSubclass(cls, superclass, msg=None)

Test that cls is (or is not) a subclass of superclass (which can be a class or a tuple of classes, as supported by [issubclass()](https://docs.python.org/3/builtins/functions.html#issubclass)). To check for the exact type, use assertIs(cls, superclass).

Added in version 3.14.

It is also possible to check the production of exceptions, warnings, and log messages using the following methods:

|  Method |   Checks that |   New in |
|  assertRaises(exc, fun, *args, kwds) |   fun(*args, kwds) raises exc |   |
|  assertRaisesRegex(exc, r, fun, *args, kwds) |   fun(*args, kwds) raises exc and the message matches regex r |   3.1 |
|  assertWarns(warn, fun, *args, kwds) |   fun(*args, kwds) raises warn |   3.2 |
|  assertWarnsRegex(warn, r, fun, *args, kwds) |   fun(*args, kwds) raises warn and the message matches regex r |   3.2 |
|  assertLogs(logger, level) |   The with block logs on logger with minimum level |   3.4 |
|  assertNoLogs(logger, level) |   The with block does not log on logger with minimum level |   3.10 |       assertRaises(exception, callable, *args, **kwds)  assertRaises(exception, *, msg=None)

Test that an exception is raised when callable is called with any positional or keyword arguments that are also passed to assertRaises(). The test passes if exception is raised, is an error if another exception is raised, or fails if no exception is raised. To catch any of a group of exceptions, a tuple containing the exception classes may be passed as exception.

If only the exception and possibly the msg arguments are given, return a context manager so that the code under test can be written inline rather than as a function:
