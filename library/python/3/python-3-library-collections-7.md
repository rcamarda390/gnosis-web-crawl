---
title: "collections — Container datatypes: deque objects   class collections.deque([iterable[, maxlen] ]) (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/collections.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use collections — Container datatypes: deque objects   class collections.deque([iterable[, maxlen] ]) (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-library-collections.md
  - by-subject/python/3/python-3-library-collections-6.md
  - by-subject/python/3/python-3-library-collections-8.md
---

# collections — Container datatypes

> Source: https://docs.python.org/3/library/collections.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use collections — Container datatypes: deque objects   class collections.deque([iterable[, maxlen] ]) (cont. 1).

## deque objects   class collections.deque([iterable[, maxlen] ]) (cont. 1)

Extend the left side of the deque by appending elements from iterable. Note, the series of left appends results in reversing the order of elements in the iterable argument.    index(value[, start[, stop] ])

Return the position of value in the deque (at or after index start and before index stop). Returns the first match or raises [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) if not found.

Added in version 3.5.     insert(index, value, /)

Insert value into the deque at position index.

If the insertion would cause a bounded deque to grow beyond maxlen, an [IndexError](https://docs.python.org/3/builtins/exceptions.html#IndexError) is raised.

Added in version 3.5.     pop()

Remove and return an element from the right side of the deque. If no elements are present, raises an [IndexError](https://docs.python.org/3/builtins/exceptions.html#IndexError).    popleft()

Remove and return an element from the left side of the deque. If no elements are present, raises an [IndexError](https://docs.python.org/3/builtins/exceptions.html#IndexError).    remove(value, /)

Remove the first occurrence of value. If not found, raises a [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError).    reverse()

Reverse the elements of the deque in-place and then return None.

Added in version 3.2.     rotate(n=1, /)

Rotate the deque n steps to the right. If n is negative, rotate to the left.

When the deque is not empty, rotating one step to the right is equivalent to d.appendleft(d.pop()), and rotating one step to the left is equivalent to d.append(d.popleft()).

Deque objects also provide one read-only attribute:   maxlen

Maximum size of a deque or None if unbounded.

Added in version 3.1.

## deque objects   class collections.deque([iterable[, maxlen] ]) (cont. 2)

In addition to the above, deques support iteration, pickling, len(d), reversed(d), copy.copy(d), copy.deepcopy(d), membership testing with the [in](https://docs.python.org/3/reference/expressions.html#in) operator, and subscript references such as d[0] to access the first element. Indexed access is O(1) at both ends but slows to O(n) in the middle. For fast random access, use lists instead.

Starting in version 3.5, deques support __add__(), __mul__(), and __imul__().

Example:

## deque objects   class collections.deque([iterable[, maxlen] ]) (cont. 3)

```
>>> from collections import deque
>>> d = deque('ghi')                 # make a new deque with three items
>>> for elem in d:                   # iterate over the deque's elements
...     print(elem.upper())
G
H
I

>>> d.append('j')                    # add a new entry to the right side
>>> d.appendleft('f')                # add a new entry to the left side
>>> d                                # show the representation of the deque
deque(['f', 'g', 'h', 'i', 'j'])

>>> d.pop()                          # return and remove the rightmost item
'j'
>>> d.popleft()                      # return and remove the leftmost item
'f'
>>> list(d)                          # list the contents of the deque
['g', 'h', 'i']
>>> d[0]                             # peek at leftmost item
'g'
>>> d[-1]                            # peek at rightmost item
'i'

>>> list(reversed(d))                # list the contents of a deque in reverse
['i', 'h', 'g']
>>> 'h' in d                         # search the deque
True
>>> d.extend('jkl')                  # add multiple elements at once
>>> d
deque(['g', 'h', 'i', 'j', 'k', 'l'])
>>> d.rotate(1)                      # right rotation
>>> d
deque(['l', 'g', 'h', 'i', 'j', 'k'])
>>> d.rotate(-1)                     # left rotation
>>> d
deque(['g', 'h', 'i', 'j', 'k', 'l'])

>>> deque(reversed(d))               # make a new deque in reverse order
deque(['l', 'k', 'j', 'i', 'h', 'g'])
>>> d.clear()                        # empty the deque
>>> d.pop()                          # cannot pop from an empty deque
Traceback (most recent call last):
    File "<pyshell#6>", line 1, in -toplevel-
        d.pop()
IndexError: pop from an empty deque

>>> d.extendleft('abc')              # extendleft() reverses the input order
>>> d
deque(['c', 'b', 'a'])

```
