---
title: "itertools — Functions creating iterators for efficient looping: itertools — Functions creating iterators for efficient l"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/itertools.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use itertools — Functions creating iterators for efficient looping: itertools — Functions creating iterators for efficient l."
relates_to:
  - by-subject/python/3/python-3-library-itertools.md
  - by-subject/python/3/python-3-library-itertools-3.md
---

# itertools — Functions creating iterators for efficient looping

> Source: https://docs.python.org/3/library/itertools.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use itertools — Functions creating iterators for efficient looping: itertools — Functions creating iterators for efficient l.

## itertools — Functions creating iterators for efficient looping (continued 2)

|  Iterator |   Arguments |   Results |   Example |
|  accumulate() |   p [,func] |   p0, p0+p1, p0+p1+p2, … |   accumulate([1,2,3,4,5]) → 1 3 6 10 15 |
|  takewhile() |   predicate, seq |   seq[0], seq[1], until predicate fails |   takewhile(lambda x: x<5, [1,4,6,3,8]) → 1 4 |
|  tee() |   it, n |   it1, it2, … itn splits one iterator into n |   tee('ABC', 2) → A B C, A B C |
|  zip_longest() |   p, q, … |   (p[0], q[0]), (p[1], q[1]), … |   zip_longest('ABCD', 'xy', fillvalue='-') → Ax By C- D- |

Combinatoric iterators:

|  Iterator |   Arguments |   Results |
|  product() |   p, q, … [repeat=1] |   cartesian product, equivalent to a nested for-loop |
|  permutations() |   p[, r] |   r-length tuples, all possible orderings, no repeated elements |
|  combinations() |   p, r |   r-length tuples, in sorted order, no repeated elements |
|  combinations_with_replacement() |   p, r |   r-length tuples, in sorted order, with repeated elements |

|  Examples |   Results |
|  product('ABCD', repeat=2) |   AA AB AC AD BA BB BC BD CA CB CC CD DA DB DC DD |
|  permutations('ABCD', 2) |   AB AC AD BA BC BD CA CB CD DA DB DC |
|  combinations('ABCD', 2) |   AB AC AD BC BD CD |
|  combinations_with_replacement('ABCD', 2) |   AA AB AC AD BB BC BD CC CD DD |

## Itertool Functions

The following functions all construct and return iterators. Some provide streams of infinite length, so they should only be accessed by functions or loops that truncate the stream.   itertools.accumulate(iterable[, function, *, initial=None])

Make an iterator that returns accumulated sums or accumulated results from other binary functions.

The function defaults to addition. The function should accept two arguments, an accumulated total and a value from the iterable.

If an initial value is provided, the accumulation will start with that value and the output will have one more element than the input iterable.

Roughly equivalent to:

```
def accumulate(iterable, function=operator.add, *, initial=None):
    'Return running totals'
    # accumulate([1,2,3,4,5]) → 1 3 6 10 15
    # accumulate([1,2,3,4,5], initial=100) → 100 101 103 106 110 115
    # accumulate([1,2,3,4,5], operator.mul) → 1 2 6 24 120

    iterator = iter(iterable)
    total = initial
    if initial is None:
        try:
            total = next(iterator)
        except StopIteration:
            return

    yield total
    for element in iterator:
        total = function(total, element)
        yield total

```

To compute a running minimum, set function to [min()](https://docs.python.org/3/builtins/functions.html#min). For a running maximum, set function to [max()](https://docs.python.org/3/builtins/functions.html#max). Or for a running product, set function to [operator.mul()](https://docs.python.org/3/library/operator.html#operator.mul). To build an [amortization table](https://www.ramseysolutions.com/real-estate/amortization-schedule), accumulate the interest and apply payments:
