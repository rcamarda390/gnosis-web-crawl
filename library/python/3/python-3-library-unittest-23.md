---
title: "unittest — Unit testing framework: Loading and running tests   class unittest.TestLoader (cont. 6)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/unittest.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use unittest — Unit testing framework: Loading and running tests   class unittest.TestLoader (cont. 6)."
relates_to:
  - by-subject/python/3/python-3-library-unittest.md
  - by-subject/python/3/python-3-library-unittest-22.md
  - by-subject/python/3/python-3-library-unittest-24.md
---

# unittest — Unit testing framework

> Source: https://docs.python.org/3/library/unittest.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use unittest — Unit testing framework: Loading and running tests   class unittest.TestLoader (cont. 6).

## Loading and running tests   class unittest.TestLoader (cont. 6)

This method can be called to signal that the set of tests being run should be aborted by setting the shouldStop attribute to True. TestRunner objects should respect this flag and return without running any additional tests.

For example, this feature is used by the TextTestRunner class to stop the test framework when the user signals an interrupt from the keyboard. Interactive tools which provide TestRunner implementations can use this in a similar manner.

The following methods of the TestResult class are used to maintain the internal data structures, and may be extended in subclasses to support additional reporting requirements. This is particularly useful in building tools which support interactive reporting while tests are being run.   startTest(test)

Called when the test case test is about to be run.    stopTest(test)

Called after the test case test has been executed, regardless of the outcome.    startTestRun()

Called once before any tests are executed.

Added in version 3.1.     stopTestRun()

Called once after all tests are executed.

Added in version 3.1.     addError(test, err)

Called when the test case test raises an unexpected exception. err is a tuple of the form returned by [sys.exc_info()](by-subject/python/3/python-3-library-sys.md): (type, value, traceback).

The default implementation appends a tuple (test, formatted_err) to the instance’s errors attribute, where formatted_err is a formatted traceback derived from err.    addFailure(test, err)

Called when the test case test signals a failure. err is a tuple of the form returned by [sys.exc_info()](by-subject/python/3/python-3-library-sys.md): (type, value, traceback).

The default implementation appends a tuple (test, formatted_err) to the instance’s failures attribute, where formatted_err is a formatted traceback derived from err.    addSuccess(test)

Called when the test case test succeeds.

## Loading and running tests   class unittest.TestLoader (cont. 7)

The default implementation does nothing.    addSkip(test, reason)

Called when the test case test is skipped. reason is the reason the test gave for skipping.

The default implementation appends a tuple (test, reason) to the instance’s skipped attribute.    addExpectedFailure(test, err)

Called when the test case test fails or errors, but was marked with the @expectedFailure decorator.

The default implementation appends a tuple (test, formatted_err) to the instance’s expectedFailures attribute, where formatted_err is a formatted traceback derived from err.    addUnexpectedSuccess(test)

Called when the test case test was marked with the @expectedFailure decorator, but succeeded.

The default implementation appends the test to the instance’s unexpectedSuccesses attribute.    addSubTest(test, subtest, outcome)

Called when a subtest finishes. test is the test case corresponding to the test method. subtest is a custom TestCase instance describing the subtest.

If outcome is [None](https://docs.python.org/3/builtins/constants.html#None), the subtest succeeded. Otherwise, it failed with an exception where outcome is a tuple of the form returned by [sys.exc_info()](by-subject/python/3/python-3-library-sys.md): (type, value, traceback).

The default implementation does nothing when the outcome is a success, and records subtest failures as normal failures.

Added in version 3.4.     addDuration(test, elapsed)

Called when the test case finishes. elapsed is the time represented in seconds, and it includes the execution of cleanup functions.

Added in version 3.12.      class unittest.TextTestResult(stream, descriptions, verbosity, *, durations=None)
