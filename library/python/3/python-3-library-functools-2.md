---
title: "functools — Higher-order functions and operations on callable objects: functools — Higher-order functions and operations"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/functools.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use functools — Higher-order functions and operations on callable objects: functools — Higher-order functions and operations."
relates_to:
  - by-subject/python/3/python-3-library-functools.md
  - by-subject/python/3/python-3-library-functools-3.md
---

# functools — Higher-order functions and operations on callable objects

> Source: https://docs.python.org/3/library/functools.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use functools — Higher-order functions and operations on callable objects: functools — Higher-order functions and operations.

## functools — Higher-order functions and operations on callable objects (continued 2)

Also, this decorator requires that the __dict__ attribute on each instance be a mutable mapping. This means it will not work with some types, such as metaclasses (since the __dict__ attributes on type instances are read-only proxies for the class namespace), and those that specify __slots__ without including __dict__ as one of the defined slots (as such classes don’t provide a __dict__ attribute at all).

If a mutable mapping is not available or if space-efficient key sharing is desired, an effect similar to @cached_property can also be achieved by stacking [@property](https://docs.python.org/3/builtins/functions.html#property) on top of @lru_cache. See [How do I cache method calls?](https://docs.python.org/3/faq/programming.html#faq-cache-method-calls) for more details on how this differs from @cached_property.

Added in version 3.8.

Changed in version 3.12: Prior to Python 3.12, cached_property included an undocumented lock to ensure that in multi-threaded usage the getter function was guaranteed to run only once per instance. However, the lock was per-property, not per-instance, which could result in unacceptably high lock contention. In Python 3.12+ this locking is removed.     functools.cmp_to_key(func)

Transform an old-style comparison function to a [key function](https://docs.python.org/3/glossary.html#term-key-function). Used with tools that accept key functions (such as [sorted()](https://docs.python.org/3/builtins/functions.html#sorted), [min()](https://docs.python.org/3/builtins/functions.html#min), [max()](https://docs.python.org/3/builtins/functions.html#max), [heapq.nlargest()](https://docs.python.org/3/library/heapq.html#heapq.nlargest), [heapq.nsmallest()](https://docs.python.org/3/library/heapq.html#heapq.nsmallest), [itertools.groupby()](by-subject/python/3/python-3-library-itertools.md)). This function is primarily used as a transition tool for programs being converted from Python 2 which supported the use of comparison functions.

## functools — Higher-order functions and operations on callable objects (continued 3)

A comparison function is any callable that accepts two arguments, compares them, and returns a negative number for less-than, zero for equality, or a positive number for greater-than. A key function is a callable that accepts one argument and returns another value to be used as the sort key.

Example:

```
sorted(iterable, key=cmp_to_key(locale.strcoll))  # locale-aware sort order

```

For sorting examples and a brief sorting tutorial, see [Sorting Techniques](https://docs.python.org/3/howto/sorting.html#sortinghowto).

Added in version 3.2.     @functools.lru_cache(user_function)  @functools.lru_cache(maxsize=128, typed=False)

Decorator to wrap a function with a memoizing callable that saves up to the maxsize most recent calls. It can save time when an expensive or I/O bound function is periodically called with the same arguments.

The cache is threadsafe so that the wrapped function can be used in multiple threads. This means that the underlying data structure will remain coherent during concurrent updates.

It is possible for the wrapped function to be called more than once if another thread makes an additional call before the initial call has been completed and cached.

Since a dictionary is used to cache results, the positional and keyword arguments to the function must be [hashable](https://docs.python.org/3/glossary.html#term-hashable).

Distinct argument patterns may be considered to be distinct calls with separate cache entries. For example, f(a=1, b=2) and f(b=2, a=1) differ in their keyword argument order and may have two separate cache entries.

If user_function is specified, it must be a callable. This allows the lru_cache decorator to be applied directly to a user function, leaving the maxsize at its default value of 128:

```
@lru_cache
def count_vowels(word):
    return sum(word.count(vowel) for vowel in 'AEIOUaeiou')

```

If maxsize is set to None, the LRU feature is disabled and the cache can grow without bound.
