---
title: "collections — Container datatypes: defaultdict objects   class collections.defaultdict(default_factory=None, /, kwargs) "
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/collections.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use collections — Container datatypes: defaultdict objects   class collections.defaultdict(default_factory=None, /, kwargs) ."
relates_to:
  - by-subject/python/3/python-3-library-collections.md
  - by-subject/python/3/python-3-library-collections-8.md
  - by-subject/python/3/python-3-library-collections-10.md
---

# collections — Container datatypes

> Source: https://docs.python.org/3/library/collections.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use collections — Container datatypes: defaultdict objects   class collections.defaultdict(default_factory=None, /, kwargs) .

## defaultdict objects   class collections.defaultdict(default_factory=None, /, kwargs)  class collections.defaultdict(default_factory, mapping, /, kwargs)  class collections.defaultdict(default_factory, iterable, /, **kwargs)

Return a new dictionary-like object. defaultdict is a subclass of the built-in [dict](https://docs.python.org/3/builtins/stdtypes.html#dict) class. It overrides one method and adds one writable instance variable. The remaining functionality is the same as for the dict class and is not documented here.

The first argument provides the initial value for the default_factory attribute; it defaults to None. All remaining arguments are treated the same as if they were passed to the [dict](https://docs.python.org/3/builtins/stdtypes.html#dict) constructor, including keyword arguments.

defaultdicts are [generic](by-subject/python/3/python-3-library-typing.md) over two types, signifying (respectively) the types of the dictionary’s keys and values.

defaultdict objects support the following method in addition to the standard [dict](https://docs.python.org/3/builtins/stdtypes.html#dict) operations:   __missing__(key, /)

If the default_factory attribute is None, this raises a [KeyError](https://docs.python.org/3/builtins/exceptions.html#KeyError) exception with the key as argument.

If default_factory is not None, it is called without arguments to provide a default value for the given key, this value is inserted in the dictionary for the key, and returned.

If calling default_factory raises an exception this exception is propagated unchanged.

This method is called by the [__getitem__()](https://docs.python.org/3/reference/datamodel.html#object.__getitem__) method of the [dict](https://docs.python.org/3/builtins/stdtypes.html#dict) class when the requested key is not found; whatever it returns or raises is then returned or raised by __getitem__().

## defaultdict objects   class collections.defaultdict(default_factory=None, /, kwargs)  class collections.defaultdict(default_factory, mapping, /, kwargs)  class collections.defaultdict(default_factory, iterable, /, **kwargs) (cont. 1)

Note that __missing__() is not called for any operations besides [__getitem__()](https://docs.python.org/3/reference/datamodel.html#object.__getitem__). This means that [get()](https://docs.python.org/3/builtins/stdtypes.html#dict.get) will, like normal dictionaries, return None as a default rather than using default_factory.

defaultdict objects support the following instance variable:   default_factory

This attribute is used by the __missing__() method; it is initialized from the first argument to the constructor, if present, or to None, if absent.

Changed in version 3.9: Added merge (|) and update (|=) operators, specified in [PEP 584](https://peps.python.org/pep-0584/).
