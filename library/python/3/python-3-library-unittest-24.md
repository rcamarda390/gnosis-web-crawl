---
title: "unittest — Unit testing framework: Loading and running tests   class unittest.TestLoader (cont. 8)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/unittest.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use unittest — Unit testing framework: Loading and running tests   class unittest.TestLoader (cont. 8)."
relates_to:
  - by-subject/python/3/python-3-library-unittest.md
  - by-subject/python/3/python-3-library-unittest-23.md
  - by-subject/python/3/python-3-library-unittest-25.md
---

# unittest — Unit testing framework

> Source: https://docs.python.org/3/library/unittest.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use unittest — Unit testing framework: Loading and running tests   class unittest.TestLoader (cont. 8).

## Loading and running tests   class unittest.TestLoader (cont. 8)

A concrete implementation of TestResult used by the TextTestRunner. Subclasses should accept **kwargs to ensure compatibility as the interface changes.

Added in version 3.2.

Changed in version 3.12: Added the durations keyword parameter.     unittest.defaultTestLoader

Instance of the TestLoader class intended to be shared. If no customization of the TestLoader is needed, this instance can be used instead of repeatedly creating new instances.    class unittest.TextTestRunner(stream=None, descriptions=True, verbosity=1, failfast=False, buffer=False, resultclass=None, warnings=None, *, tb_locals=False, durations=None)

A basic test runner implementation that outputs results to a stream. If stream is None, the default, [sys.stderr](by-subject/python/3/python-3-library-sys.md) is used as the output stream. This class has a few configurable parameters, but is essentially very simple. Graphical applications which run test suites should provide alternate implementations. Such implementations should accept **kwargs as the interface to construct runners changes when features are added to unittest.

By default this runner shows [DeprecationWarning](https://docs.python.org/3/builtins/exceptions.html#DeprecationWarning), [PendingDeprecationWarning](https://docs.python.org/3/builtins/exceptions.html#PendingDeprecationWarning), [ResourceWarning](https://docs.python.org/3/builtins/exceptions.html#ResourceWarning) and [ImportWarning](https://docs.python.org/3/builtins/exceptions.html#ImportWarning) even if they are [ignored by default](https://docs.python.org/3/library/warnings.html#warning-ignored). This behavior can be overridden using Python’s -Wd or -Wa options (see [Warning control](by-subject/python/3/python-3-using-cmdline.md)) and leaving warnings to None.

Changed in version 3.2: Added the warnings parameter.

Changed in version 3.2: The default stream is set to [sys.stderr](by-subject/python/3/python-3-library-sys.md) at instantiation time rather than import time.

Changed in version 3.5: Added the tb_locals parameter.

## Loading and running tests   class unittest.TestLoader (cont. 9)

Changed in version 3.12: Added the durations parameter.    _makeResult()

This method returns the instance of TestResult used by run(). It is not intended to be called directly, but can be overridden in subclasses to provide a custom TestResult.

_makeResult() instantiates the class or callable passed in the TextTestRunner constructor as the resultclass argument. It defaults to TextTestResult if no resultclass is provided. The result class is instantiated with the following arguments:

```
stream, descriptions, verbosity

```

     run(test)

This method is the main public interface to the TextTestRunner. This method takes a TestSuite or TestCase instance. A TestResult is created by calling _makeResult() and the test(s) are run and the results printed to stdout.     unittest.main(module='__main__', defaultTest=None, argv=None, testRunner=None, testLoader=unittest.defaultTestLoader, exit=True, verbosity=1, failfast=None, catchbreak=None, buffer=None, warnings=None)

A command-line program that loads a set of tests from module and runs them; this is primarily for making test modules conveniently executable. The simplest use for this function is to include the following line at the end of a test script:

```
if __name__ == '__main__':
    unittest.main()

```

You can run tests with more detailed information by passing in the verbosity argument:

```
if __name__ == '__main__':
    unittest.main(verbosity=2)

```

The defaultTest argument is either the name of a single test or an iterable of test names to run if no test names are specified via argv. If not specified or None and no test names are provided via argv, all tests found in module are run.
