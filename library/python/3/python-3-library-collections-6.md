---
title: "collections — Container datatypes: Counter objects (cont. 4)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/collections.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use collections — Container datatypes: Counter objects (cont. 4)."
relates_to:
  - by-subject/python/3/python-3-library-collections.md
  - by-subject/python/3/python-3-library-collections-5.md
  - by-subject/python/3/python-3-library-collections-7.md
---

# collections — Container datatypes

> Source: https://docs.python.org/3/library/collections.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use collections — Container datatypes: Counter objects (cont. 4).

## Counter objects (cont. 4)

Counters were primarily designed to work with positive integers to represent running counts; however, care was taken to not unnecessarily preclude use cases needing other types or negative values. To help with those use cases, this section documents the minimum range and type restrictions.
- The Counter class itself is a dictionary subclass with no restrictions on its keys and values. The values are intended to be numbers representing counts, but you could store anything in the value field.
- The most_common() method requires only that the values be orderable.
- For in-place operations such as c[key] += 1, the value type need only support addition and subtraction. So fractions, floats, and decimals would work and negative values are supported. The same is also true for update() and subtract() which allow negative and zero values for both inputs and outputs.
- The multiset methods are designed only for use cases with positive values. The inputs may be negative or zero, but only outputs with positive values are created. There are no type restrictions, but the value type needs to support addition, subtraction, and comparison.
- The elements() method requires integer counts. It ignores zero and negative counts.

## Counter objects (cont. 5)

See also
- [Bag class](https://www.gnu.org/software/smalltalk/manual-base/html_node/Bag.html) in Smalltalk.
- Wikipedia entry for [Multisets](https://en.wikipedia.org/wiki/Multiset).
- [C++ multisets](http://www.java2s.com/Tutorial/Cpp/0380__set-multiset/Catalog0380__set-multiset.htm) tutorial with examples.
- For mathematical operations on multisets and their use cases, see Knuth, Donald. The Art of Computer Programming Volume II, Section 4.6.3, Exercise 19.
- To enumerate all distinct multisets of a given size over a given set of elements, see [itertools.combinations_with_replacement()](by-subject/python/3/python-3-library-itertools.md):

```
map(Counter, combinations_with_replacement('ABC', 2)) # --> AA AB AC BB BC CC

```

## deque objects   class collections.deque([iterable[, maxlen] ])

Returns a new deque object initialized left-to-right (using append()) with data from iterable. If iterable is not specified, the new deque is empty.

Deques are a generalization of stacks and queues (the name is pronounced “deck” and is short for “double-ended queue”). Deques support thread-safe, memory efficient appends and pops from either side of the deque with approximately the same O(1) performance in either direction.

Though [list](https://docs.python.org/3/builtins/stdtypes.html#list) objects support similar operations, they are optimized for fast fixed-length operations and incur O(n) memory movement costs for pop(0) and insert(0, v) operations which change both the size and position of the underlying data representation.

If maxlen is not specified or is None, deques may grow to an arbitrary length. Otherwise, the deque is bounded to the specified maximum length. Once a bounded length deque is full, when new items are added, a corresponding number of items are discarded from the opposite end. Bounded length deques provide functionality similar to the tail filter in Unix. They are also useful for tracking transactions and other pools of data where only the most recent activity is of interest.

Deques are [generic](by-subject/python/3/python-3-library-typing.md) over the type of their contents.

Deque objects support the following methods:   append(item, /)

Add item to the right side of the deque.    appendleft(item, /)

Add item to the left side of the deque.    clear()

Remove all elements from the deque leaving it with length 0.    copy()

Create a shallow copy of the deque.

Added in version 3.5.     count(value, /)

Count the number of deque elements equal to value.

Added in version 3.2.     extend(iterable, /)

Extend the right side of the deque by appending elements from the iterable argument.    extendleft(iterable, /)
