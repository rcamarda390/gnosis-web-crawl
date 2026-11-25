---
title: "unittest — Unit testing framework: Test cases   class unittest.TestCase(methodName='runTest') (cont. 6)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/unittest.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use unittest — Unit testing framework: Test cases   class unittest.TestCase(methodName='runTest') (cont. 6)."
relates_to:
  - by-subject/python/3/python-3-library-unittest.md
  - by-subject/python/3/python-3-library-unittest-11.md
  - by-subject/python/3/python-3-library-unittest-13.md
---

# unittest — Unit testing framework

> Source: https://docs.python.org/3/library/unittest.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use unittest — Unit testing framework: Test cases   class unittest.TestCase(methodName='runTest') (cont. 6).

## Test cases   class unittest.TestCase(methodName='runTest') (cont. 6)

```
with self.assertRaises(SomeException):
    do_something()

```

When used as a context manager, assertRaises() accepts the additional keyword argument msg.

The context manager will store the caught exception object in its exception attribute. This can be useful if the intention is to perform additional checks on the exception raised:

```
with self.assertRaises(SomeException) as cm:
    do_something()

the_exception = cm.exception
self.assertEqual(the_exception.error_code, 3)

```

Changed in version 3.1: Added the ability to use assertRaises() as a context manager.

Changed in version 3.2: Added the exception attribute.

Changed in version 3.3: Added the msg keyword argument when used as a context manager.     assertRaisesRegex(exception, regex, callable, *args, **kwds)  assertRaisesRegex(exception, regex, *, msg=None)

Like assertRaises() but also tests that regex matches on the string representation of the raised exception. regex may be a regular expression object or a string containing a regular expression suitable for use by [re.search()](by-subject/python/3/python-3-library-re.md). Examples:

```
self.assertRaisesRegex(ValueError, "invalid literal for.*XYZ'$",
                       int, 'XYZ')

```

or:

```
with self.assertRaisesRegex(ValueError, 'literal'):
   int('XYZ')

```

Added in version 3.1: Added under the name assertRaisesRegexp.

Changed in version 3.2: Renamed to assertRaisesRegex().

Changed in version 3.3: Added the msg keyword argument when used as a context manager.     assertWarns(warning, callable, *args, **kwds)  assertWarns(warning, *, msg=None)

Test that a warning is triggered when callable is called with any positional or keyword arguments that are also passed to assertWarns(). The test passes if warning is triggered and fails if it isn’t. Any exception is an error. To catch any of a group of warnings, a tuple containing the warning classes may be passed as warning.

## Test cases   class unittest.TestCase(methodName='runTest') (cont. 7)

If only the warning and possibly the msg arguments are given, return a context manager so that the code under test can be written inline rather than as a function:

```
with self.assertWarns(SomeWarning):
    do_something()

```

When used as a context manager, assertWarns() accepts the additional keyword argument msg.

The context manager will store the caught warning object in its warning attribute, and the source line which triggered the warnings in the filename and lineno attributes. This can be useful if the intention is to perform additional checks on the warning caught:

```
with self.assertWarns(SomeWarning) as cm:
    do_something()

self.assertIn('myfile.py', cm.filename)
self.assertEqual(320, cm.lineno)

```

The context managers can be nested to test that multiple different warnings are emitted:

```
with (self.assertWarns(SomeWarning),
      self.assertWarns(OtherWarning)):
    do_something()

```

This method works regardless of the warning filters in place when it is called.

Added in version 3.2.

Changed in version 3.3: Added the msg keyword argument when used as a context manager.

Changed in version 3.15: Warnings that do not match the specified category are no longer swallowed. Nested context managers are now supported.     assertWarnsRegex(warning, regex, callable, *args, **kwds)  assertWarnsRegex(warning, regex, *, msg=None)

Like assertWarns() but also tests that regex matches on the message of the triggered warning. regex may be a regular expression object or a string containing a regular expression suitable for use by [re.search()](by-subject/python/3/python-3-library-re.md). Example:

```
self.assertWarnsRegex(DeprecationWarning,
                      r'legacy_function\(\) is deprecated',
                      legacy_function, 'XYZ')

```

or:

```
with self.assertWarnsRegex(RuntimeWarning, 'unsafe frobnicating'):
    frobnicate('/etc/passwd')

```
