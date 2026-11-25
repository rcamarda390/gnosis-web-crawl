---
title: "unittest — Unit testing framework: Test cases   class unittest.TestCase(methodName='runTest') (cont. 12)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/unittest.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use unittest — Unit testing framework: Test cases   class unittest.TestCase(methodName='runTest') (cont. 12)."
relates_to:
  - by-subject/python/3/python-3-library-unittest.md
  - by-subject/python/3/python-3-library-unittest-14.md
  - by-subject/python/3/python-3-library-unittest-16.md
---

# unittest — Unit testing framework

> Source: https://docs.python.org/3/library/unittest.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use unittest — Unit testing framework: Test cases   class unittest.TestCase(methodName='runTest') (cont. 12).

## Test cases   class unittest.TestCase(methodName='runTest') (cont. 12)

Added in version 3.2.     assertStartsWith(s, prefix, msg=None)    assertNotStartsWith(s, prefix, msg=None)

Test that the Unicode or byte string s starts (or does not start) with a prefix. prefix can also be a tuple of strings to try.

Added in version 3.14.     assertEndsWith(s, suffix, msg=None)    assertNotEndsWith(s, suffix, msg=None)

Test that the Unicode or byte string s ends (or does not end) with a suffix. suffix can also be a tuple of strings to try.

Added in version 3.14.     assertHasAttr(obj, name, msg=None)    assertNotHasAttr(obj, name, msg=None)

Test that the object obj has (or has not) an attribute name.

Added in version 3.14.

The assertEqual() method dispatches the equality check for objects of the same type to different type-specific methods. These methods are already implemented for most of the built-in types, but it’s also possible to register new methods using addTypeEqualityFunc():   addTypeEqualityFunc(typeobj, function)

Registers a type-specific method called by assertEqual() to check if two objects of exactly the same typeobj (not subclasses) compare equal. function must take two positional arguments and a third msg=None keyword argument just as assertEqual() does. It must raise self.failureException(msg) when inequality between the first two parameters is detected – possibly providing useful information and explaining the inequalities in details in the error message.

Added in version 3.1.

The list of type-specific methods automatically used by assertEqual() are summarized in the following table. Note that it’s usually not necessary to invoke these methods directly.

## Test cases   class unittest.TestCase(methodName='runTest') (cont. 13)

|  Method |   Used to compare |   New in |
|  assertMultiLineEqual(a, b) |   strings |   3.1 |
|  assertSequenceEqual(a, b) |   sequences |   3.1 |
|  assertListEqual(a, b) |   lists |   3.1 |
|  assertTupleEqual(a, b) |   tuples |   3.1 |
|  assertSetEqual(a, b) |   sets or frozensets |   3.1 |
|  assertDictEqual(a, b) |   dicts |   3.1 |       assertMultiLineEqual(first, second, msg=None)

Test that the multiline string first is equal to the string second. When not equal a diff of the two strings highlighting the differences will be included in the error message. This method is used by default when comparing strings with assertEqual().

Added in version 3.1.     assertSequenceEqual(first, second, msg=None, seq_type=None)

Tests that two sequences are equal. If a seq_type is supplied, both first and second must be instances of seq_type or a failure will be raised. If the sequences are different an error message is constructed that shows the difference between the two.

This method is not called directly by assertEqual(), but it’s used to implement assertListEqual() and assertTupleEqual().

Added in version 3.1.     assertListEqual(first, second, msg=None)  assertTupleEqual(first, second, msg=None)

Tests that two lists or tuples are equal. If not, an error message is constructed that shows only the differences between the two. An error is also raised if either of the parameters are of the wrong type. These methods are used by default when comparing lists or tuples with assertEqual().

Added in version 3.1.     assertSetEqual(first, second, msg=None)
