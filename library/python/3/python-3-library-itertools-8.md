---
title: "itertools — Functions creating iterators for efficient looping: Itertool Functions (cont. 11)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/itertools.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use itertools — Functions creating iterators for efficient looping: Itertool Functions (cont. 11)."
relates_to:
  - by-subject/python/3/python-3-library-itertools.md
  - by-subject/python/3/python-3-library-itertools-7.md
  - by-subject/python/3/python-3-library-itertools-9.md
---

# itertools — Functions creating iterators for efficient looping

> Source: https://docs.python.org/3/library/itertools.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use itertools — Functions creating iterators for efficient looping: Itertool Functions (cont. 11).

## Itertool Functions (cont. 11)

The flattening property makes tee iterators efficiently peekable:

```
def lookahead(tee_iterator):
     "Return the next value without moving the input forward"
     [forked_iterator] = tee(tee_iterator, 1)
     return next(forked_iterator)

```

```
>>> iterator = iter('abcdef')
>>> [iterator] = tee(iterator, 1)   # Make the input peekable
>>> next(iterator)                  # Move the iterator forward
'a'
>>> lookahead(iterator)             # Check next value
'b'
>>> next(iterator)                  # Continue moving forward
'b'

```

tee iterators are not threadsafe. A [RuntimeError](https://docs.python.org/3/builtins/exceptions.html#RuntimeError) may be raised when simultaneously using iterators returned by the same tee() call, even if the original iterable is threadsafe.

This itertool may require significant auxiliary storage (depending on how much temporary data needs to be stored). In general, if one iterator uses most or all of the data before another iterator starts, it is faster to use [list()](https://docs.python.org/3/builtins/stdtypes.html#list) instead of tee().    itertools.zip_longest(*iterables, fillvalue=None)

Make an iterator that aggregates elements from each of the iterables.

If the iterables are of uneven length, missing values are filled-in with fillvalue. If not specified, fillvalue defaults to None.

Iteration continues until the longest iterable is [exhausted](https://docs.python.org/3/glossary.html#term-exhausted).

Roughly equivalent to:

## Itertool Functions (cont. 12)

```
def zip_longest(*iterables, fillvalue=None):
    # zip_longest('ABCD', 'xy', fillvalue='-') → Ax By C- D-

    iterators = list(map(iter, iterables))
    num_active = len(iterators)
    if not num_active:
        return

    while True:
        values = []
        for i, iterator in enumerate(iterators):
            try:
                value = next(iterator)
            except StopIteration:
                num_active -= 1
                if not num_active:
                    return
                iterators[i] = repeat(fillvalue)
                value = fillvalue
            values.append(value)
        yield tuple(values)

```

If one of the iterables is potentially infinite, then the zip_longest() function should be wrapped with something that limits the number of calls (for example islice() or takewhile()).

## Itertools Recipes

This section shows recipes for creating an extended toolset using the existing itertools as building blocks.

The primary purpose of the itertools recipes is educational. The recipes show various ways of thinking about individual tools — for example, that chain.from_iterable is related to the concept of flattening. The recipes also give ideas about ways that the tools can be combined — for example, how starmap() and repeat() can work together. The recipes also show patterns for using itertools with the [operator](https://docs.python.org/3/library/operator.html#module-operator) and [collections](by-subject/python/3/python-3-library-collections.md) modules as well as with the built-in itertools such as map(), filter(), reversed(), and enumerate().

A secondary purpose of the recipes is to serve as an incubator. The accumulate(), compress(), and pairwise() itertools started out as recipes. Currently, the sliding_window(), derangements(), and sieve() recipes are being tested to see whether they prove their worth.

Substantially all of these recipes and many, many others can be installed from the [more-itertools](https://pypi.org/project/more-itertools/) project found on the Python Package Index:

```
python -m pip install more-itertools

```

Many of the recipes offer the same high performance as the underlying toolset. Superior memory performance is kept by processing elements one at a time rather than bringing the whole iterable into memory all at once. Code volume is kept small by linking the tools together in a [functional style](https://www.cs.kent.ac.uk/people/staff/dat/miranda/whyfp90.pdf). High speed is retained by preferring “vectorized” building blocks over the use of for-loops and [generators](https://docs.python.org/3/glossary.html#term-generator) which incur interpreter overhead.
