---
title: "unittest — Unit testing framework: Loading and running tests   class unittest.TestLoader (cont. 10)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/unittest.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use unittest — Unit testing framework: Loading and running tests   class unittest.TestLoader (cont. 10)."
relates_to:
  - by-subject/python/3/python-3-library-unittest.md
  - by-subject/python/3/python-3-library-unittest-24.md
  - by-subject/python/3/python-3-library-unittest-26.md
---

# unittest — Unit testing framework

> Source: https://docs.python.org/3/library/unittest.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use unittest — Unit testing framework: Loading and running tests   class unittest.TestLoader (cont. 10).

## Loading and running tests   class unittest.TestLoader (cont. 10)

The argv argument can be a list of options passed to the program, with the first element being the program name. If not specified or None, the values of [sys.argv](by-subject/python/3/python-3-library-sys.md) are used.

The testRunner argument can either be a test runner class or an already created instance of it. By default main calls [sys.exit()](by-subject/python/3/python-3-library-sys.md) with an exit code indicating success (0) or failure (1) of the tests run. An exit code of 5 indicates that no tests were run or skipped.

The testLoader argument has to be a TestLoader instance, and defaults to defaultTestLoader.

main supports being used from the interactive interpreter by passing in the argument exit=False. This displays the result on standard output without calling [sys.exit()](by-subject/python/3/python-3-library-sys.md):

```
>>> from unittest import main
>>> main(module='test_module', exit=False)

```

The failfast, catchbreak and buffer parameters have the same effect as the same-name command-line options.

The warnings argument specifies the [warning filter](https://docs.python.org/3/library/warnings.html#warning-filter) that should be used while running the tests. If it’s not specified, it will remain None if a -W option is passed to python (see [Warning control](by-subject/python/3/python-3-using-cmdline.md)), otherwise it will be set to 'default'.

Calling main returns an object with the result attribute that contains the result of the tests run as a unittest.TestResult.

Changed in version 3.1: The exit parameter was added.

Changed in version 3.2: The verbosity, failfast, catchbreak, buffer and warnings parameters were added.

Changed in version 3.4: The defaultTest parameter was changed to also accept an iterable of test names.

#### load_tests Protocol

Added in version 3.2.

Modules or packages can customize how tests are loaded from them during normal test runs or test discovery by implementing a function called load_tests.

## Loading and running tests   class unittest.TestLoader (cont. 11)

If a test module defines load_tests it will be called by TestLoader.loadTestsFromModule() with the following arguments:

```
load_tests(loader, standard_tests, pattern)

```

where pattern is passed straight through from loadTestsFromModule. It defaults to None.

It should return a TestSuite.

loader is the instance of TestLoader doing the loading. standard_tests are the tests that would be loaded by default from the module. It is common for test modules to only want to add or remove tests from the standard set of tests. The third argument is used when loading packages as part of test discovery.

A typical load_tests function that loads tests from a specific set of TestCase classes may look like:

```
test_cases = (TestCase1, TestCase2, TestCase3)

def load_tests(loader, tests, pattern):
    suite = TestSuite()
    for test_class in test_cases:
        tests = loader.loadTestsFromTestCase(test_class)
        suite.addTests(tests)
    return suite

```

If discovery is started in a directory containing a package, either from the command line or by calling TestLoader.discover(), then the package __init__.py will be checked for load_tests. If that function does not exist, discovery will recurse into the package as though it were just another directory. Otherwise, discovery of the package’s tests will be left up to load_tests which is called with the following arguments:

```
load_tests(loader, standard_tests, pattern)

```

This should return a TestSuite representing all the tests from the package. (standard_tests will only contain tests collected from __init__.py.)

Because the pattern is passed into load_tests the package is free to continue (and potentially modify) test discovery. A ‘do nothing’ load_tests function for a test package would look like:
