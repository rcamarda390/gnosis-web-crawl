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
  - by-subject/python/3/python-3-library-functools-4.md
  - by-subject/python/3/python-3-library-functools-6.md
---

# functools — Higher-order functions and operations on callable objects

> Source: https://docs.python.org/3/library/functools.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use functools — Higher-order functions and operations on callable objects: functools — Higher-order functions and operations.

## functools — Higher-order functions and operations on callable objects (continued 8)

```
>>> say_to_world = partial(print, Placeholder, Placeholder, "world!")
>>> say_to_world('Hello', 'dear')
Hello dear world!

```

Calling say_to_world('Hello') raises a [TypeError](https://docs.python.org/3/builtins/exceptions.html#TypeError), because only one positional argument is provided, but there are two placeholders that must be filled in.

If partial() is applied to an existing partial object, Placeholder sentinels of the input object are filled in with new positional arguments. A placeholder can be retained by inserting a new Placeholder sentinel to the place held by a previous Placeholder:

```
>>> from functools import partial, Placeholder as _
>>> remove = partial(str.replace, _, _, '')
>>> message = 'Hello, dear dear world!'
>>> remove(message, ' dear')
'Hello, world!'
>>> remove_dear = partial(remove, _, ' dear')
>>> remove_dear(message)
'Hello, world!'
>>> remove_first_dear = partial(remove_dear, _, 1)
>>> remove_first_dear(message)
'Hello, dear world!'

```

Placeholder cannot be passed to partial() as a keyword argument.

Changed in version 3.14: Added support for Placeholder in positional arguments.     class functools.partialmethod(func, /, *args, **keywords)

Return a new partialmethod descriptor which behaves like partial except that it is designed to be used as a method definition rather than being directly callable.

func must be a [descriptor](https://docs.python.org/3/glossary.html#term-descriptor) or a callable (objects which are both, like normal functions, are handled as descriptors).

When func is a descriptor (such as a normal Python function, [classmethod()](https://docs.python.org/3/builtins/functions.html#classmethod), [staticmethod()](https://docs.python.org/3/builtins/functions.html#staticmethod), [abstractmethod()](https://docs.python.org/3/library/abc.html#abc.abstractmethod) or another instance of partialmethod), calls to __get__ are delegated to the underlying descriptor, and an appropriate partial object returned as the result.

## functools — Higher-order functions and operations on callable objects (continued 9)

When func is a non-descriptor callable, an appropriate bound method is created dynamically. This behaves like a normal Python function when used as a method: the self argument will be inserted as the first positional argument, even before the args and keywords supplied to the partialmethod constructor.

Example:

```
>>> class Cell:
...     def __init__(self):
...         self._alive = False
...     @property
...     def alive(self):
...         return self._alive
...     def set_state(self, state):
...         self._alive = bool(state)
...     set_alive = partialmethod(set_state, True)
...     set_dead = partialmethod(set_state, False)
...
>>> c = Cell()
>>> c.alive
False
>>> c.set_alive()
>>> c.alive
True

```

Added in version 3.4.     functools.reduce(function, iterable, /[, initial])

Apply function of two arguments cumulatively to the items of iterable, from left to right, so as to reduce the iterable to a single value. For example, reduce(lambda x, y: x+y, [1, 2, 3, 4, 5]) calculates ((((1+2)+3)+4)+5). The left argument, x, is the accumulated value and the right argument, y, is the update value from the iterable. If the optional initial is present, it is placed before the items of the iterable in the calculation, and serves as a default when the iterable is empty. If initial is not given and iterable contains only one item, the first item is returned.

Roughly equivalent to:

```
initial_missing = sentinel('initial_missing')

def reduce(function, iterable, /, initial=initial_missing):
    it = iter(iterable)
    if initial is initial_missing:
        value = next(it)
    else:
        value = initial
    for element in it:
        value = function(value, element)
    return value

```

See [itertools.accumulate()](by-subject/python/3/python-3-library-itertools.md) for an iterator that yields all intermediate values.

Changed in version 3.14: initial is now supported as a keyword argument.     @functools.singledispatch
