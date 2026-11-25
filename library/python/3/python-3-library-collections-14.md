---
title: "collections — Container datatypes: OrderedDict objects (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/collections.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use collections — Container datatypes: OrderedDict objects (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-library-collections.md
  - by-subject/python/3/python-3-library-collections-13.md
  - by-subject/python/3/python-3-library-collections-15.md
---

# collections — Container datatypes

> Source: https://docs.python.org/3/library/collections.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use collections — Container datatypes: OrderedDict objects (cont. 1).

## OrderedDict objects (cont. 1)

A regular [dict](https://docs.python.org/3/builtins/stdtypes.html#dict) can emulate OrderedDict’s od.move_to_end(k, last=True) with d[k] = d.pop(k) which will move the key and its associated value to the rightmost (last) position.

A regular [dict](https://docs.python.org/3/builtins/stdtypes.html#dict) does not have an efficient equivalent for OrderedDict’s od.move_to_end(k, last=False) which moves the key and its associated value to the leftmost (first) position.
- Until Python 3.8, [dict](https://docs.python.org/3/builtins/stdtypes.html#dict) lacked a [__reversed__()](https://docs.python.org/3/reference/datamodel.html#object.__reversed__) method.    class collections.OrderedDict(kwargs)  class collections.OrderedDict(mapping, /, kwargs)  class collections.OrderedDict(iterable, /, **kwargs)

Return an instance of a [dict](https://docs.python.org/3/builtins/stdtypes.html#dict) subclass that has methods specialized for rearranging dictionary order.

Added in version 3.1.    popitem(last=True)

The popitem() method for ordered dictionaries returns and removes a (key, value) pair. The pairs are returned in LIFO order if last is true or FIFO order if false.    move_to_end(key, last=True)

Move an existing key to either end of an ordered dictionary. The item is moved to the right end if last is true (the default) or to the beginning if last is false. Raises [KeyError](https://docs.python.org/3/builtins/exceptions.html#KeyError) if the key does not exist:

```
>>> d = OrderedDict.fromkeys('abcde')
>>> d.move_to_end('b')
>>> ''.join(d)
'acdeb'
>>> d.move_to_end('b', last=False)
>>> ''.join(d)
'bacde'

```

Added in version 3.2.

In addition to the usual mapping methods, ordered dictionaries also support reverse iteration using [reversed()](https://docs.python.org/3/builtins/functions.html#reversed).

Equality tests between OrderedDict objects are order-sensitive and are roughly equivalent to list(od1.items())==list(od2.items()).

## OrderedDict objects (cont. 2)

Equality tests between OrderedDict objects and other [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping) objects are order-insensitive like regular dictionaries. This allows OrderedDict objects to be substituted anywhere a regular dictionary is used.

Changed in version 3.5: The items, keys, and values [views](https://docs.python.org/3/glossary.html#term-dictionary-view) of OrderedDict now support reverse iteration using [reversed()](https://docs.python.org/3/builtins/functions.html#reversed).

Changed in version 3.6: With the acceptance of [PEP 468](https://peps.python.org/pep-0468/), order is retained for keyword arguments passed to the OrderedDict constructor and its [update()](https://docs.python.org/3/builtins/stdtypes.html#dict.update) method.

Changed in version 3.9: Added merge (|) and update (|=) operators, specified in [PEP 584](https://peps.python.org/pep-0584/).
