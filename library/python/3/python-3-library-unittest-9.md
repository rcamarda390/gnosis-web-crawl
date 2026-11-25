---
title: "unittest — Unit testing framework: Test cases   class unittest.TestCase(methodName='runTest')"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/unittest.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use unittest — Unit testing framework: Test cases   class unittest.TestCase(methodName='runTest')."
relates_to:
  - by-subject/python/3/python-3-library-unittest.md
  - by-subject/python/3/python-3-library-unittest-8.md
  - by-subject/python/3/python-3-library-unittest-10.md
---

# unittest — Unit testing framework

> Source: https://docs.python.org/3/library/unittest.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use unittest — Unit testing framework: Test cases   class unittest.TestCase(methodName='runTest').

## Test cases   class unittest.TestCase(methodName='runTest')

Instances of the TestCase class represent the logical test units in the unittest universe. This class is intended to be used as a base class, with specific tests being implemented by concrete subclasses. This class implements the interface needed by the test runner to allow it to drive the tests, and methods that the test code can use to check for and report various kinds of failure.

Each instance of TestCase will run a single base method: the method named methodName. In most uses of TestCase, you will neither change the methodName nor reimplement the default runTest() method.

Changed in version 3.2: TestCase can be instantiated successfully without providing a methodName. This makes it easier to experiment with TestCase from the interactive interpreter.

TestCase instances provide three groups of methods: one group used to run the test, another used by the test implementation to check conditions and report failures, and some inquiry methods allowing information about the test itself to be gathered.

Methods in the first group (running the test) are:   setUp()

Method called to prepare the test fixture. This is called immediately before calling the test method; other than [AssertionError](https://docs.python.org/3/builtins/exceptions.html#AssertionError) or SkipTest, any exception raised by this method will be considered an error rather than a test failure. The default implementation does nothing.    tearDown()

## Test cases   class unittest.TestCase(methodName='runTest') (cont. 1)

Method called immediately after the test method has been called and the result recorded. This is called even if the test method raised an exception, so the implementation in subclasses may need to be particularly careful about checking internal state. Any exception, other than [AssertionError](https://docs.python.org/3/builtins/exceptions.html#AssertionError) or SkipTest, raised by this method will be considered an additional error rather than a test failure (thus increasing the total number of reported errors). This method will only be called if the setUp() succeeds, regardless of the outcome of the test method. The default implementation does nothing.    setUpClass()

A class method called before tests in an individual class are run. setUpClass is called with the class as the only argument and must be decorated as a [@classmethod](https://docs.python.org/3/builtins/functions.html#classmethod):

```
@classmethod
def setUpClass(cls):
    ...

```

See Class and Module Fixtures for more details.

Added in version 3.2.     tearDownClass()

A class method called after tests in an individual class have run. tearDownClass is called with the class as the only argument and must be decorated as a [@classmethod](https://docs.python.org/3/builtins/functions.html#classmethod):

```
@classmethod
def tearDownClass(cls):
    ...

```

See Class and Module Fixtures for more details.

Added in version 3.2.     run(result=None)

Run the test, collecting the result into the TestResult object passed as result. If result is omitted or None, a temporary result object is created (by calling the defaultTestResult() method) and used. The result object is returned to run()’s caller.

The same effect may be had by simply calling the TestCase instance.

Changed in version 3.3: Previous versions of run did not return the result. Neither did calling an instance.     skipTest(reason)
