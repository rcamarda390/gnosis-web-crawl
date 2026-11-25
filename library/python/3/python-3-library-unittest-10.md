---
title: "unittest — Unit testing framework: Test cases   class unittest.TestCase(methodName='runTest') (cont. 2)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/unittest.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use unittest — Unit testing framework: Test cases   class unittest.TestCase(methodName='runTest') (cont. 2)."
relates_to:
  - by-subject/python/3/python-3-library-unittest.md
  - by-subject/python/3/python-3-library-unittest-9.md
  - by-subject/python/3/python-3-library-unittest-11.md
---

# unittest — Unit testing framework

> Source: https://docs.python.org/3/library/unittest.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use unittest — Unit testing framework: Test cases   class unittest.TestCase(methodName='runTest') (cont. 2).

## Test cases   class unittest.TestCase(methodName='runTest') (cont. 2)

Calling this during a test method or setUp() skips the current test. See Skipping tests and expected failures for more information.

Added in version 3.1.     subTest(msg=None, **params)

Return a context manager which executes the enclosed code block as a subtest. msg and params are optional, arbitrary values which are displayed whenever a subtest fails, allowing you to identify them clearly.

A test case can contain any number of subtest declarations, and they can be arbitrarily nested.

See Distinguishing test iterations using subtests for more information.

Added in version 3.4.     debug()

Run the test without collecting the result. This allows exceptions raised by the test to be propagated to the caller, and can be used to support running tests under a debugger.

The TestCase class provides several assert methods to check for and report failures. The following table lists the most commonly used methods (see the tables below for more assert methods):

## Test cases   class unittest.TestCase(methodName='runTest') (cont. 3)

|  Method |   Checks that |   New in |
|  assertEqual(a, b) |   a == b |   |
|  assertNotEqual(a, b) |   a != b |   |
|  assertTrue(x) |   bool(x) is True |   |
|  assertFalse(x) |   bool(x) is False |   |
|  assertIs(a, b) |   a is b |   3.1 |
|  assertIsNot(a, b) |   a is not b |   3.1 |
|  assertIsNone(x) |   x is None |   3.1 |
|  assertIsNotNone(x) |   x is not None |   3.1 |
|  assertIn(a, b) |   a in b |   3.1 |
|  assertNotIn(a, b) |   a not in b |   3.1 |
|  assertIsInstance(a, b) |   isinstance(a, b) |   3.2 |
|  assertNotIsInstance(a, b) |   not isinstance(a, b) |   3.2 |
|  assertIsSubclass(a, b) |   issubclass(a, b) |   3.14 |
|  assertNotIsSubclass(a, b) |   not issubclass(a, b) |   3.14 |

All the assert methods accept a msg argument that, if specified, is used as the error message on failure (see also longMessage). Note that the msg keyword argument can be passed to assertRaises(), assertRaisesRegex(), assertWarns(), assertWarnsRegex() only when they are used as a context manager.   assertEqual(first, second, msg=None)

Test that first and second are equal. If the values do not compare equal, the test will fail.
