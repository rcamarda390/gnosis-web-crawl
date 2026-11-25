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
  - by-subject/python/3/python-3-library-functools-6.md
  - by-subject/python/3/python-3-library-functools-8.md
---

# functools — Higher-order functions and operations on callable objects

> Source: https://docs.python.org/3/library/functools.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use functools — Higher-order functions and operations on callable objects: functools — Higher-order functions and operations.

## functools — Higher-order functions and operations on callable objects (continued 12)

Where there is no registered implementation for a specific type, its method resolution order is used to find a more generic implementation. The original function decorated with @singledispatch is registered for the base [object](https://docs.python.org/3/builtins/functions.html#object) type, which means it is used if no better implementation is found.

If an implementation is registered to an [abstract base class](https://docs.python.org/3/glossary.html#term-abstract-base-class), virtual subclasses of the base class will be dispatched to that implementation:

```
>>> from collections.abc import Mapping
>>> @fun.register
... def _(arg: Mapping, verbose=False):
...     if verbose:
...         print("Keys & Values")
...     for key, value in arg.items():
...         print(key, "=>", value)
...
>>> fun({"a": "b"})
a => b

```

To check which implementation the generic function will choose for a given type, use the dispatch() attribute:

```
>>> fun.dispatch(float)
<function fun_num at 0x1035a2840>
>>> fun.dispatch(dict)    # note: default implementation
<function fun at 0x103fe0000>

```

To access all registered implementations, use the read-only registry attribute:

```
>>> fun.registry.keys()
dict_keys([<class 'NoneType'>, <class 'int'>, <class 'object'>,
          <class 'decimal.Decimal'>, <class 'list'>,
          <class 'float'>])
>>> fun.registry[float]
<function fun_num at 0x1035a2840>
>>> fun.registry[object]
<function fun at 0x103fe0000>

```

Added in version 3.4.

Changed in version 3.7: The register() attribute now supports using type annotations.

Changed in version 3.11: The register() attribute now supports [typing.Union](by-subject/python/3/python-3-library-typing.md) as a type annotation.     class functools.singledispatchmethod(func)

Transform a method into a [single-dispatch](https://docs.python.org/3/glossary.html#term-single-dispatch) [generic function](https://docs.python.org/3/glossary.html#term-generic-function).

## functools — Higher-order functions and operations on callable objects (continued 13)

To define a generic method, decorate it with the @singledispatchmethod decorator. When defining a method using @singledispatchmethod, note that the dispatch happens on the type of the first non-self or non-cls argument:

```
class Negator:
    @singledispatchmethod
    def neg(self, arg):
        raise NotImplementedError("Cannot negate a")

    @neg.register
    def _(self, arg: int):
        return -arg

    @neg.register
    def _(self, arg: bool):
        return not arg

```

@singledispatchmethod supports nesting with other decorators such as [@classmethod](https://docs.python.org/3/builtins/functions.html#classmethod). Note that to allow for dispatcher.register, singledispatchmethod must be the outer most decorator. Here is the Negator class with the neg methods bound to the class, rather than an instance of the class:

```
class Negator:
    @singledispatchmethod
    @classmethod
    def neg(cls, arg):
        raise NotImplementedError("Cannot negate a")

    @neg.register
    @classmethod
    def _(cls, arg: int):
        return -arg

    @neg.register
    @classmethod
    def _(cls, arg: bool):
        return not arg

```

The same pattern can be used for other similar decorators: [@staticmethod](https://docs.python.org/3/builtins/functions.html#staticmethod), [@abstractmethod](https://docs.python.org/3/library/abc.html#abc.abstractmethod), and others.

Added in version 3.8.

Changed in version 3.15: Added support of non-[descriptor](https://docs.python.org/3/glossary.html#term-descriptor) callables.     functools.update_wrapper(wrapper, wrapped, assigned=WRAPPER_ASSIGNMENTS, updated=WRAPPER_UPDATES)
