---
title: "itertools — Functions creating iterators for efficient looping: Itertool Functions (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/itertools.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use itertools — Functions creating iterators for efficient looping: Itertool Functions (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-library-itertools.md
  - by-subject/python/3/python-3-library-itertools-2.md
  - by-subject/python/3/python-3-library-itertools-4.md
---

# itertools — Functions creating iterators for efficient looping

> Source: https://docs.python.org/3/library/itertools.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use itertools — Functions creating iterators for efficient looping: Itertool Functions (cont. 1).

## Itertool Functions (cont. 1)

```
>>> data = [3, 4, 6, 2, 1, 9, 0, 7, 5, 8]
>>> list(accumulate(data, max))              # running maximum
[3, 4, 6, 6, 6, 9, 9, 9, 9, 9]
>>> list(accumulate(data, operator.mul))     # running product
[3, 12, 72, 144, 144, 1296, 0, 0, 0, 0]

# Amortize a 5% loan of 1000 with 10 annual payments of 90
>>> update = lambda balance, payment: round(balance * 1.05) - payment
>>> list(accumulate(repeat(90, 10), update, initial=1_000))
[1000, 960, 918, 874, 828, 779, 728, 674, 618, 559, 497]

```

See [functools.reduce()](by-subject/python/3/python-3-library-functools.md) for a similar function that returns only the final accumulated value.

Added in version 3.2.

Changed in version 3.3: Added the optional function parameter.

Changed in version 3.8: Added the optional initial parameter.     itertools.batched(iterable, n, *, strict=False)

Batch data from the iterable into tuples of length n. The last batch may be shorter than n.

If strict is true, will raise a [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) if the final batch is shorter than n.

Loops over the input iterable and accumulates data into tuples up to size n. The input is consumed lazily, just enough to fill a batch. The result is yielded as soon as the batch is full or when the input iterable is [exhausted](https://docs.python.org/3/glossary.html#term-exhausted):

```
>>> flattened_data = ['roses', 'red', 'violets', 'blue', 'sugar', 'sweet']
>>> unflattened = list(batched(flattened_data, 2))
>>> unflattened
[('roses', 'red'), ('violets', 'blue'), ('sugar', 'sweet')]

```

Roughly equivalent to:

```
def batched(iterable, n, *, strict=False):
    # batched('ABCDEFG', 3) → ABC DEF G
    if n < 1:
        raise ValueError('n must be at least one')
    iterator = iter(iterable)
    while batch := tuple(islice(iterator, n)):
        if strict and len(batch) != n:
            raise ValueError('batched(): incomplete batch')
        yield batch

```

Added in version 3.12.

## Itertool Functions (cont. 2)

Changed in version 3.13: Added the strict option.     itertools.chain(*iterables)

Make an iterator that returns elements from the first iterable until it is [exhausted](https://docs.python.org/3/glossary.html#term-exhausted), then proceeds to the next iterable, until all of the iterables are exhausted. This combines multiple data sources into a single iterator. Roughly equivalent to:

```
def chain(*iterables):
    # chain('ABC', 'DEF') → A B C D E F
    for iterable in iterables:
        yield from iterable

```

Note that [unpacking in comprehensions](https://docs.python.org/3/reference/expressions.html#unpacking-comprehensions) provides similar functionality so that list(chain(p, q)) could be written as [*s for s in (p, q)].    classmethod chain.from_iterable(iterable)

Alternate constructor for chain(). Gets chained inputs from a single iterable argument that is evaluated lazily. Roughly equivalent to:

```
def from_iterable(iterables):
    # chain.from_iterable(['ABC', 'DEF']) → A B C D E F
    for iterable in iterables:
        yield from iterable

```

Note that [unpacking in comprehensions](https://docs.python.org/3/reference/expressions.html#unpacking-comprehensions) provides similar functionality so that list(chain.from_iterable(iterables)) could be written as [*s for s in iterables].    itertools.combinations(iterable, r)

Return r length subsequences of elements from the input iterable.

The output is a subsequence of product() keeping only entries that are subsequences of the iterable. The length of the output is given by [math.comb()](https://docs.python.org/3/library/math.html#math.comb) which computes n! / r! / (n - r)! when 0 ≤ r ≤ n or zero when r > n.

The combination tuples are emitted in lexicographic order according to the order of the input iterable. If the input iterable is sorted, the output tuples will be produced in sorted order.

Elements are treated as unique based on their position, not on their value. If the input elements are unique, there will be no repeated values within each combination.
