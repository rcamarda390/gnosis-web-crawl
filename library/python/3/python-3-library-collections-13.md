---
title: "collections — Container datatypes: namedtuple() Factory Function for Tuples with Named Fields (cont. 4)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/collections.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use collections — Container datatypes: namedtuple() Factory Function for Tuples with Named Fields (cont. 4)."
relates_to:
  - by-subject/python/3/python-3-library-collections.md
  - by-subject/python/3/python-3-library-collections-12.md
  - by-subject/python/3/python-3-library-collections-14.md
---

# collections — Container datatypes

> Source: https://docs.python.org/3/library/collections.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use collections — Container datatypes: namedtuple() Factory Function for Tuples with Named Fields (cont. 4).

## namedtuple() Factory Function for Tuples with Named Fields (cont. 4)

Docstrings can be customized by making direct assignments to the __doc__ fields:

```
>>> Book = namedtuple('Book', ['id', 'title', 'authors'])
>>> Book.__doc__ += ': Hardcover book in active collection'
>>> Book.id.__doc__ = '13-digit ISBN'
>>> Book.title.__doc__ = 'Title of first printing'
>>> Book.authors.__doc__ = 'List of authors sorted by last name'

```

Changed in version 3.5: Property docstrings became writeable.

See also
- See [typing.NamedTuple](by-subject/python/3/python-3-library-typing.md) for a way to add type hints for named tuples. It also provides an elegant notation using the [class](https://docs.python.org/3/reference/compound_stmts.html#class) keyword:

```
class Component(NamedTuple):
    part_number: int
    weight: float
    description: Optional[str] = None

```

- See [types.SimpleNamespace()](https://docs.python.org/3/library/types.html#types.SimpleNamespace) for a mutable namespace based on an underlying dictionary instead of a tuple.
- The [dataclasses](by-subject/python/3/python-3-library-dataclasses.md) module provides a decorator and functions for automatically adding generated special methods to user-defined classes.

## OrderedDict objects

Ordered dictionaries are just like regular dictionaries but have some extra capabilities relating to ordering operations. They have become less important now that the built-in [dict](https://docs.python.org/3/builtins/stdtypes.html#dict) class gained the ability to remember insertion order (this new behavior became guaranteed in Python 3.7).

Some differences from [dict](https://docs.python.org/3/builtins/stdtypes.html#dict) still remain:
- The regular [dict](https://docs.python.org/3/builtins/stdtypes.html#dict) was designed to be very good at mapping operations. Tracking insertion order was secondary.
- The OrderedDict was designed to be good at reordering operations. Space efficiency, iteration speed, and the performance of update operations were secondary.
- The OrderedDict algorithm can handle frequent reordering operations better than [dict](https://docs.python.org/3/builtins/stdtypes.html#dict). As shown in the recipes below, this makes it suitable for implementing various kinds of LRU caches.
- The equality operation for OrderedDict checks for matching order.

A regular [dict](https://docs.python.org/3/builtins/stdtypes.html#dict) can emulate the order sensitive equality test with p == q and all(k1 == k2 for k1, k2 in zip(p, q)).
- The popitem() method of OrderedDict has a different signature. It accepts an optional argument to specify which item is popped.

A regular [dict](https://docs.python.org/3/builtins/stdtypes.html#dict) can emulate OrderedDict’s od.popitem(last=True) with d.popitem() which is guaranteed to pop the rightmost (last) item.

A regular [dict](https://docs.python.org/3/builtins/stdtypes.html#dict) can emulate OrderedDict’s od.popitem(last=False) with (k := next(iter(d)), d.pop(k)) which will return and remove the leftmost (first) item if it exists.
- OrderedDict has a move_to_end() method to efficiently reposition an element to an endpoint.
