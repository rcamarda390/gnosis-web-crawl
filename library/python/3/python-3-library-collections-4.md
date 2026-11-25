---
title: "collections — Container datatypes: Counter objects"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/collections.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use collections — Container datatypes: Counter objects."
relates_to:
  - by-subject/python/3/python-3-library-collections.md
  - by-subject/python/3/python-3-library-collections-3.md
  - by-subject/python/3/python-3-library-collections-5.md
---

# collections — Container datatypes

> Source: https://docs.python.org/3/library/collections.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use collections — Container datatypes: Counter objects.

## Counter objects

A counter tool is provided to support convenient and rapid tallies. For example:

```
>>> # Tally occurrences of words in a list
>>> cnt = Counter()
>>> for word in ['red', 'blue', 'red', 'green', 'blue', 'blue']:
...     cnt[word] += 1
...
>>> cnt
Counter({'blue': 3, 'red': 2, 'green': 1})

>>> # Find the ten most common words in Hamlet
>>> import re
>>> words = re.findall(r'\w+', open('hamlet.txt').read().lower())
>>> Counter(words).most_common(10)
[('the', 1143), ('and', 966), ('to', 762), ('of', 669), ('i', 631),
 ('you', 554),  ('a', 546), ('my', 514), ('hamlet', 471), ('in', 451)]

```

    class collections.Counter(kwargs)  class collections.Counter(iterable, /, kwargs)  class collections.Counter(mapping, /, **kwargs)

A Counter is a [dict](https://docs.python.org/3/builtins/stdtypes.html#dict) subclass for counting [hashable](https://docs.python.org/3/glossary.html#term-hashable) objects. It is a collection where elements are stored as dictionary keys and their counts are stored as dictionary values. Counts are allowed to be any integer value including zero or negative counts. The Counter class is similar to bags or multisets in other languages.

Elements are counted from an iterable or initialized from another mapping (or counter):

```
>>> c = Counter()                           # a new, empty counter
>>> c = Counter('gallahad')                 # a new counter from an iterable
>>> c = Counter({'red': 4, 'blue': 2})      # a new counter from a mapping
>>> c = Counter(cats=4, dogs=8)             # a new counter from keyword args

```

Counter objects have a dictionary interface except that they return a zero count for missing items instead of raising a [KeyError](https://docs.python.org/3/builtins/exceptions.html#KeyError):

```
>>> c = Counter(['eggs', 'ham'])
>>> c['bacon']                              # count of a missing element is zero
0

```

Setting a count to zero does not remove an element from a counter. Use del to remove it entirely:

## Counter objects (cont. 1)

```
>>> c['sausage'] = 0                        # counter entry with a zero count
>>> del c['sausage']                        # del actually removes the entry

```

Added in version 3.1.

Changed in version 3.7: As a [dict](https://docs.python.org/3/builtins/stdtypes.html#dict) subclass, Counter inherited the capability to remember insertion order. Math operations on Counter objects also preserve order. Results are ordered according to when an element is first encountered in the left operand and then by the order encountered in the right operand.

Counter objects support additional methods beyond those available for all dictionaries:   elements()

Return an iterator over elements repeating each as many times as its count. Elements are returned in the order first encountered. If an element’s count is less than one, elements() will ignore it.

```
>>> c = Counter(a=4, b=2, c=0, d=-2)
>>> sorted(c.elements())
['a', 'a', 'a', 'a', 'b', 'b']

```

     most_common(n=None)

Return a list of the n most common elements and their counts from the most common to the least. If n is omitted or None, most_common() returns all elements in the counter. Elements with equal counts are ordered in the order first encountered:

```
>>> Counter('abracadabra').most_common(3)
[('a', 5), ('b', 2), ('r', 2)]

```

     subtract(kwargs)  subtract(iterable, /, kwargs)  subtract(mapping, /, **kwargs)

Elements are subtracted from an iterable or from another mapping (or counter). Like [dict.update()](https://docs.python.org/3/builtins/stdtypes.html#dict.update) but subtracts counts instead of replacing them. Both inputs and outputs may be zero or negative.

```
>>> c = Counter(a=4, b=2, c=0, d=-2)
>>> d = Counter(a=1, b=2, c=3, d=4)
>>> c.subtract(d)
>>> c
Counter({'a': 3, 'b': 0, 'c': -3, 'd': -6})

```

Added in version 3.2.     total()

Compute the sum of the counts.

```
>>> c = Counter(a=10, b=5, c=0)
>>> c.total()
15

```

Added in version 3.10.
