---
title: "unittest — Unit testing framework: Command-Line Interface"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/unittest.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use unittest — Unit testing framework: Command-Line Interface."
relates_to:
  - by-subject/python/3/python-3-library-unittest.md
  - by-subject/python/3/python-3-library-unittest-2.md
  - by-subject/python/3/python-3-library-unittest-4.md
---

# unittest — Unit testing framework

> Source: https://docs.python.org/3/library/unittest.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use unittest — Unit testing framework: Command-Line Interface.

## Command-Line Interface

The unittest module can be used from the command line to run tests from modules, classes or even individual test methods:

```
python -m unittest test_module1 test_module2
python -m unittest test_module.TestClass
python -m unittest test_module.TestClass.test_method

```

You can pass in a list with any combination of module names, and fully qualified class or method names.

Test modules can be specified by file path as well:

```
python -m unittest tests/test_something.py

```

This allows you to use the shell filename completion to specify the test module. The file specified must still be importable as a module. The path is converted to a module name by removing the ‘.py’ and converting path separators into ‘.’. If you want to execute a test file that isn’t importable as a module you should execute the file directly instead.

You can run tests with more detail (higher verbosity) by passing in the -v flag:

```
python -m unittest -v test_module

```

When executed without arguments Test Discovery is started:

```
python -m unittest

```

For a list of all the command-line options:

```
python -m unittest -h

```

Changed in version 3.2: In earlier versions it was only possible to run individual test methods and not modules or classes.

Added in version 3.14: Output is colorized by default and can be [controlled using environment variables](by-subject/python/3/python-3-using-cmdline.md).

## Command-line options

unittest supports these command-line options:   -b, --buffer

The standard output and standard error streams are buffered during the test run. Output during a passing test is discarded. Output is echoed normally on test fail or error and is added to the failure messages.    -c, --catch

Control-C during the test run waits for the current test to end and then reports all the results so far. A second Control-C raises the normal [KeyboardInterrupt](https://docs.python.org/3/builtins/exceptions.html#KeyboardInterrupt) exception.

See Signal Handling for the functions that provide this functionality.    -f, --failfast

Stop the test run on the first error or failure.    -k

Only run test methods and classes that match the pattern or substring. This option may be used multiple times, in which case all test cases that match any of the given patterns are included.

Patterns that contain a wildcard character (*) are matched against the test name using [fnmatch.fnmatchcase()](https://docs.python.org/3/library/fnmatch.html#fnmatch.fnmatchcase); otherwise simple case-sensitive substring matching is used.

Patterns are matched against the fully qualified test method name as imported by the test loader.

For example, -k foo matches foo_tests.SomeTest.test_something, bar_tests.SomeTest.test_foo, but not bar_tests.FooTest.test_something.    --locals

Show local variables in tracebacks.    --durations N

Show the N slowest test cases (N=0 for all).

Added in version 3.2: The command-line options -b, -c and -f were added.

Added in version 3.5: The command-line option --locals.

Added in version 3.7: The command-line option -k.

Added in version 3.12: The command-line option --durations.

The command line can also be used for test discovery, for running all of the tests in a project or just a subset.
