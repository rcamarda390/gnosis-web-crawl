---
title: "unittest — Unit testing framework: Test cases   class unittest.TestCase(methodName='runTest') (cont. 8)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/unittest.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use unittest — Unit testing framework: Test cases   class unittest.TestCase(methodName='runTest') (cont. 8)."
relates_to:
  - by-subject/python/3/python-3-library-unittest.md
  - by-subject/python/3/python-3-library-unittest-12.md
  - by-subject/python/3/python-3-library-unittest-14.md
---

# unittest — Unit testing framework

> Source: https://docs.python.org/3/library/unittest.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use unittest — Unit testing framework: Test cases   class unittest.TestCase(methodName='runTest') (cont. 8).

## Test cases   class unittest.TestCase(methodName='runTest') (cont. 8)

The context managers can be nested to test that multiple different warnings are emitted:

```
with (self.assertWarnsRegex(SomeWarning, regex1),
      self.assertWarnsRegex(OtherWarning, regex2)):
    do_something()

```

Added in version 3.2.

Changed in version 3.3: Added the msg keyword argument when used as a context manager.

Changed in version 3.15: Warnings that do not match the specified category or regex are no longer swallowed. Nested context managers are now supported.     assertLogs(logger=None, level=None, formatter=None)

A context manager to test that at least one message is logged on the logger or one of its children, with at least the given level.

If given, logger should be a [logging.Logger](by-subject/python/3/python-3-library-logging.md) object or a [str](https://docs.python.org/3/builtins/stdtypes.html#str) giving the name of a logger. The default is the root logger, which will catch all messages that were not blocked by a non-propagating descendent logger.

If given, level should be either a numeric logging level or its string equivalent (for example either "ERROR" or [logging.ERROR](by-subject/python/3/python-3-library-logging.md)). The default is [logging.INFO](by-subject/python/3/python-3-library-logging.md).

If given, formatter should be a [logging.Formatter](by-subject/python/3/python-3-library-logging.md) object. The default is a formatter with format string "%(levelname)s:%(name)s:%(message)s"

The test passes if at least one message emitted inside the with block matches the logger and level conditions, otherwise it fails.

The object returned by the context manager is a recording helper which keeps tracks of the matching log messages. It has two attributes:   records

A list of [logging.LogRecord](by-subject/python/3/python-3-library-logging.md) objects of the matching log messages.    output

A list of [str](https://docs.python.org/3/builtins/stdtypes.html#str) objects with the formatted output of matching messages.

Example:

## Test cases   class unittest.TestCase(methodName='runTest') (cont. 9)

```
with self.assertLogs('foo', level='INFO') as cm:
    logging.getLogger('foo').info('first message')
    logging.getLogger('foo.bar').error('second message')
self.assertEqual(cm.output, ['INFO:foo:first message',
                             'ERROR:foo.bar:second message'])

```

Added in version 3.4.

Changed in version 3.15: Now accepts a formatter to control how messages are formatted.     assertNoLogs(logger=None, level=None)

A context manager to test that no messages are logged on the logger or one of its children, with at least the given level.

If given, logger should be a [logging.Logger](by-subject/python/3/python-3-library-logging.md) object or a [str](https://docs.python.org/3/builtins/stdtypes.html#str) giving the name of a logger. The default is the root logger, which will catch all messages.

If given, level should be either a numeric logging level or its string equivalent (for example either "ERROR" or [logging.ERROR](by-subject/python/3/python-3-library-logging.md)). The default is [logging.INFO](by-subject/python/3/python-3-library-logging.md).

Unlike assertLogs(), nothing will be returned by the context manager.

Added in version 3.10.

There are also other methods used to perform more specific checks, such as:
