---
title: "collections — Container datatypes"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/collections.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use collections — Container datatypes."
relates_to:
  - by-subject/python/3/python-3-library-collections-2.md
---

# collections — Container datatypes

> Source: https://docs.python.org/3/library/collections.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use collections — Container datatypes.

Source code: [Lib/collections/__init__.py](https://github.com/python/cpython/tree/3.15/Lib/collections/__init__.py)

This module implements specialized container datatypes providing alternatives to Python’s general purpose built-in containers, [dict](https://docs.python.org/3/builtins/stdtypes.html#dict), [list](https://docs.python.org/3/builtins/stdtypes.html#list), [set](https://docs.python.org/3/builtins/stdtypes.html#set), and [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple).

|  namedtuple() |   factory function for creating tuple subclasses with named fields |
|  deque |   list-like container with fast appends and pops on either end |
|  ChainMap |   dict-like class for creating a single view of multiple mappings |
|  Counter |   dict subclass for counting [hashable](https://docs.python.org/3/glossary.html#term-hashable) objects |
|  OrderedDict |   dict subclass that remembers the order entries were added |
|  defaultdict |   dict subclass that calls a factory function to supply missing values |
|  UserDict |   wrapper around dictionary objects for easier dict subclassing |
|  UserList |   wrapper around list objects for easier list subclassing |
|  UserString |   wrapper around string objects for easier string subclassing |

## ChainMap objects

Added in version 3.3.

A ChainMap class is provided for quickly linking a number of mappings so they can be treated as a single unit. It is often much faster than creating a new dictionary and running multiple [update()](https://docs.python.org/3/builtins/stdtypes.html#dict.update) calls.

The class can be used to simulate nested scopes and is useful in templating.   class collections.ChainMap(*maps)

A ChainMap groups multiple dicts or other mappings together to create a single, updateable view. If no maps are specified, a single empty dictionary is provided so that a new chain always has at least one mapping.

The underlying mappings are stored in a list. That list is public and can be accessed or updated using the maps attribute. There is no other state.

Lookups search the underlying mappings successively until a key is found. In contrast, writes, updates, and deletions only operate on the first mapping.

A ChainMap incorporates the underlying mappings by reference. So, if one of the underlying mappings gets updated, those changes will be reflected in ChainMap.

All of the usual dictionary methods are supported. In addition, there is a maps attribute, a method for creating new subcontexts, and a property for accessing all but the first mapping:   maps

A user updateable list of mappings. The list is ordered from first-searched to last-searched. It is the only stored state and can be modified to change which mappings are searched. The list should always contain at least one mapping.    new_child(m=None, **kwargs)
