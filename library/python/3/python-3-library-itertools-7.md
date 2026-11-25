---
title: "itertools — Functions creating iterators for efficient looping: Itertool Functions (cont. 9)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/itertools.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use itertools — Functions creating iterators for efficient looping: Itertool Functions (cont. 9)."
relates_to:
  - by-subject/python/3/python-3-library-itertools.md
  - by-subject/python/3/python-3-library-itertools-6.md
  - by-subject/python/3/python-3-library-itertools-8.md
---

# itertools — Functions creating iterators for efficient looping

> Source: https://docs.python.org/3/library/itertools.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use itertools — Functions creating iterators for efficient looping: Itertool Functions (cont. 9).

## Itertool Functions (cont. 9)

This function is roughly equivalent to the following code, except that the actual implementation does not build up intermediate results in memory:

```
def product(*iterables, repeat=1):
    # product('ABCD', 'xy') → Ax Ay Bx By Cx Cy Dx Dy
    # product(range(2), repeat=3) → 000 001 010 011 100 101 110 111

    if repeat < 0:
        raise ValueError('repeat argument cannot be negative')
    pools = [tuple(pool) for pool in iterables] * repeat

    result = [[]]
    for pool in pools:
        result = [x+[y] for x in result for y in pool]

    for prod in result:
        yield tuple(prod)

```

Before product() runs, it completely consumes the input iterables, keeping pools of values in memory to generate the products. Accordingly, it is only useful with finite inputs.    itertools.repeat(object[, times])

Make an iterator that returns object over and over again. Runs indefinitely unless the times argument is specified.

Roughly equivalent to:

```
def repeat(object, times=None):
    # repeat(10, 3) → 10 10 10
    if times is None:
        while True:
            yield object
    else:
        for i in range(times):
            yield object

```

A common use for repeat is to supply a stream of constant values to map or zip:

```
>>> list(map(pow, range(10), repeat(2)))
[0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

```

     itertools.starmap(function, iterable)

Make an iterator that computes the function using arguments obtained from the iterable. Used instead of [map()](https://docs.python.org/3/builtins/functions.html#map) when argument parameters have already been “pre-zipped” into tuples.

The difference between [map()](https://docs.python.org/3/builtins/functions.html#map) and starmap() parallels the distinction between function(a,b) and function(*c). Roughly equivalent to:

```
def starmap(function, iterable):
    # starmap(pow, [(2,5), (3,2), (10,3)]) → 32 9 1000
    for args in iterable:
        yield function(*args)

```

     itertools.takewhile(predicate, iterable)

## Itertool Functions (cont. 10)

Make an iterator that returns elements from the iterable as long as the predicate is true. Roughly equivalent to:

```
def takewhile(predicate, iterable):
    # takewhile(lambda x: x<5, [1,4,6,3,8]) → 1 4
    for x in iterable:
        if not predicate(x):
            break
        yield x

```

Note, the element that first fails the predicate condition is consumed from the input iterator and there is no way to access it. This could be an issue if an application wants to further consume the input iterator after takewhile has been run to [exhaustion](https://docs.python.org/3/glossary.html#term-exhausted). To work around this problem, consider using [more-itertools before_and_after()](https://more-itertools.readthedocs.io/en/stable/api.html#more_itertools.before_and_after) instead.    itertools.tee(iterable, n=2)

Return n independent iterators from a single iterable.

Roughly equivalent to:

```
def tee(iterable, n=2):
    if n < 0:
        raise ValueError
    if n == 0:
        return ()
    iterator = _tee(iterable)
    result = [iterator]
    for _ in range(n - 1):
        result.append(_tee(iterator))
    return tuple(result)

class _tee:

    def __init__(self, iterable):
        it = iter(iterable)
        if isinstance(it, _tee):
            self.iterator = it.iterator
            self.link = it.link
        else:
            self.iterator = it
            self.link = [None, None]

    def __iter__(self):
        return self

    def __next__(self):
        link = self.link
        if link[1] is None:
            link[0] = next(self.iterator)
            link[1] = [None, None]
        value, self.link = link
        return value

```

When the input iterable is already a tee iterator object, all members of the return tuple are constructed as if they had been produced by the upstream tee() call. This “flattening step” allows nested tee() calls to share the same underlying data chain and to have a single update step rather than a chain of calls.
