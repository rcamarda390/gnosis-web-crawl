---
title: "collections — Container datatypes: UserList objects"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/collections.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use collections — Container datatypes: UserList objects."
relates_to:
  - by-subject/python/3/python-3-library-collections.md
  - by-subject/python/3/python-3-library-collections-15.md
---

# collections — Container datatypes

> Source: https://docs.python.org/3/library/collections.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use collections — Container datatypes: UserList objects.

## UserList objects

This class acts as a wrapper around list objects. It is a useful base class for your own list-like classes which can inherit from them and override existing methods or add new ones. In this way, one can add new behaviors to lists.

The need for this class has been partially supplanted by the ability to subclass directly from [list](https://docs.python.org/3/builtins/stdtypes.html#list); however, this class can be easier to work with because the underlying list is accessible as an attribute.   class collections.UserList([list])

Class that simulates a list. The instance’s contents are kept in a regular list, which is accessible via the data attribute of UserList instances. The instance’s contents are initially set to a copy of list, defaulting to the empty list []. list can be any iterable, for example a real Python list or a UserList object.

In addition to supporting the methods and operations of mutable sequences, UserList instances provide the following attribute:   data

A real [list](https://docs.python.org/3/builtins/stdtypes.html#list) object used to store the contents of the UserList class.

Subclassing requirements: Subclasses of UserList are expected to offer a constructor which can be called with either no arguments or one argument. List operations which return a new sequence attempt to create an instance of the actual implementation class. To do so, it assumes that the constructor can be called with a single parameter, which is a sequence object used as a data source.

If a derived class does not wish to comply with this requirement, all of the special methods supported by this class will need to be overridden; please consult the sources for information about the methods which need to be provided in that case.

## UserString objects

The class, UserString acts as a wrapper around string objects. The need for this class has been partially supplanted by the ability to subclass directly from [str](https://docs.python.org/3/builtins/stdtypes.html#str); however, this class can be easier to work with because the underlying string is accessible as an attribute.   class collections.UserString(seq)

Class that simulates a string object. The instance’s content is kept in a regular string object, which is accessible via the data attribute of UserString instances. The instance’s contents are initially set to a copy of seq. The seq argument can be any object which can be converted into a string using the built-in [str()](https://docs.python.org/3/builtins/stdtypes.html#str) function.

In addition to supporting the methods and operations of strings, UserString instances provide the following attribute:   data

A real [str](https://docs.python.org/3/builtins/stdtypes.html#str) object used to store the contents of the UserString class.

Changed in version 3.5: New methods __getnewargs__, __rmod__, casefold, format_map, isprintable, and maketrans.
