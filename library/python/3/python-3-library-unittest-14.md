---
title: "unittest — Unit testing framework: Test cases   class unittest.TestCase(methodName='runTest') (cont. 10)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/unittest.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use unittest — Unit testing framework: Test cases   class unittest.TestCase(methodName='runTest') (cont. 10)."
relates_to:
  - by-subject/python/3/python-3-library-unittest.md
  - by-subject/python/3/python-3-library-unittest-13.md
  - by-subject/python/3/python-3-library-unittest-15.md
---

# unittest — Unit testing framework

> Source: https://docs.python.org/3/library/unittest.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use unittest — Unit testing framework: Test cases   class unittest.TestCase(methodName='runTest') (cont. 10).

## Test cases   class unittest.TestCase(methodName='runTest') (cont. 10)

|  Method |   Checks that |   New in |
|  assertAlmostEqual(a, b) |   round(a-b, 7) == 0 |   |
|  assertNotAlmostEqual(a, b) |   round(a-b, 7) != 0 |   |
|  assertGreater(a, b) |   a > b |   3.1 |
|  assertGreaterEqual(a, b) |   a >= b |   3.1 |
|  assertLess(a, b) |   a < b |   3.1 |
|  assertLessEqual(a, b) |   a <= b |   3.1 |
|  assertRegex(s, r) |   r.search(s) |   3.1 |
|  assertNotRegex(s, r) |   not r.search(s) |   3.2 |
|  assertCountEqual(a, b) |   a contains the same elements as b, regardless of their order. |   3.2 |
|  assertStartsWith(a, b) |   a.startswith(b) |   3.14 |
|  assertNotStartsWith(a, b) |   not a.startswith(b) |   3.14 |
|  assertEndsWith(a, b) |   a.endswith(b) |   3.14 |
|  assertNotEndsWith(a, b) |   not a.endswith(b) |   3.14 |
|  assertHasAttr(a, b) |   hasattr(a, b) |   3.14 |
|  assertNotHasAttr(a, b) |   not hasattr(a, b) |   3.14 |       assertAlmostEqual(first, second, places=7, msg=None, delta=None)  assertNotAlmostEqual(first, second, places=7, msg=None, delta=None)

Test that first and second are approximately (or not approximately) equal by computing the difference, rounding to the given number of decimal places (default 7), and comparing to zero. Note that these methods round the values to the given number of decimal places (i.e. like the [round()](https://docs.python.org/3/builtins/functions.html#round) function) and not significant digits.

## Test cases   class unittest.TestCase(methodName='runTest') (cont. 11)

If delta is supplied instead of places then the difference between first and second must be less or equal to (or greater than) delta.

Supplying both delta and places raises a [TypeError](https://docs.python.org/3/builtins/exceptions.html#TypeError).

Changed in version 3.2: assertAlmostEqual() automatically considers almost equal objects that compare equal. assertNotAlmostEqual() automatically fails if the objects compare equal. Added the delta keyword argument.     assertGreater(first, second, msg=None)  assertGreaterEqual(first, second, msg=None)  assertLess(first, second, msg=None)  assertLessEqual(first, second, msg=None)

Test that first is respectively >, >=, < or <= than second depending on the method name. If not, the test will fail:

```
>>> self.assertGreaterEqual(3, 4)
AssertionError: "3" unexpectedly not greater than or equal to "4"

```

Added in version 3.1.     assertRegex(text, regex, msg=None)  assertNotRegex(text, regex, msg=None)

Test that a regex search matches (or does not match) text. In case of failure, the error message will include the pattern and the text (or the pattern and the part of text that unexpectedly matched). regex may be a regular expression object or a string containing a regular expression suitable for use by [re.search()](by-subject/python/3/python-3-library-re.md).

Added in version 3.1: Added under the name assertRegexpMatches.

Changed in version 3.2: The method assertRegexpMatches() has been renamed to assertRegex().

Added in version 3.2: assertNotRegex().     assertCountEqual(first, second, msg=None)

Test that sequence first contains the same elements as second, regardless of their order. When they don’t, an error message listing the differences between the sequences will be generated.

Duplicate elements are not ignored when comparing first and second. It verifies whether each element has the same count in both sequences. Equivalent to: assertEqual(Counter(list(first)), Counter(list(second))) but works with sequences of unhashable objects as well.
