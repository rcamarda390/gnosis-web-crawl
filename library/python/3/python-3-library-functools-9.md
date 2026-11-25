---
title: "functools — Higher-order functions and operations on callable objects: partial Objects"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/functools.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use functools — Higher-order functions and operations on callable objects: partial Objects."
relates_to:
  - by-subject/python/3/python-3-library-functools.md
  - by-subject/python/3/python-3-library-functools-8.md
---

# functools — Higher-order functions and operations on callable objects

> Source: https://docs.python.org/3/library/functools.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use functools — Higher-order functions and operations on callable objects: partial Objects.

## partial Objects

partial objects are callable objects created by partial(). They have three read-only attributes:   partial.func

A callable object or function. Calls to the partial object will be forwarded to func with new arguments and keywords.    partial.args

The leftmost positional arguments that will be prepended to the positional arguments provided to a partial object call.    partial.keywords

The keyword arguments that will be supplied when the partial object is called.

partial objects are like [function objects](https://docs.python.org/3/reference/datamodel.html#user-defined-funcs) in that they are callable, weak referenceable, and can have attributes. There are some important differences. For instance, the [__name__](https://docs.python.org/3/builtins/stdtypes.html#definition.__name__) and [__doc__](https://docs.python.org/3/builtins/stdtypes.html#definition.__doc__) attributes are not created automatically.
