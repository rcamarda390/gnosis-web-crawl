---
title: "typing — Support for type hints: Functions and decorators   typing.cast(typ, val) (cont. 7)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/typing.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use typing — Support for type hints: Functions and decorators   typing.cast(typ, val) (cont. 7)."
relates_to:
  - by-subject/python/3/python-3-library-typing.md
  - by-subject/python/3/python-3-library-typing-31.md
  - by-subject/python/3/python-3-library-typing-33.md
---

# typing — Support for type hints

> Source: https://docs.python.org/3/library/typing.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use typing — Support for type hints: Functions and decorators   typing.cast(typ, val) (cont. 7).

## Functions and decorators   typing.cast(typ, val) (cont. 7)

```
class Base:
    def log_status(self) -> None:
        ...

class Sub(Base):
    @override
    def log_status(self) -> None:  # Okay: overrides Base.log_status
        ...

    @override
    def done(self) -> None:  # Error reported by type checker
        ...

```

There is no runtime checking of this property.

The decorator will attempt to set an __override__ attribute to True on the decorated object. Thus, a check like if getattr(obj, "__override__", False) can be used at runtime to determine whether an object obj has been marked as an override. If the decorated object does not support setting attributes, the decorator returns the object unchanged without raising an exception.

See [PEP 698](https://peps.python.org/pep-0698/) for more details.

Added in version 3.12.     @typing.disjoint_base

Decorator to mark a class as a disjoint base.

Type checkers do not allow child classes of a disjoint base C to inherit from other disjoint bases that are not parent or child classes of C.

For example:

```
@disjoint_base
class Disjoint1: pass

@disjoint_base
class Disjoint2: pass

class Disjoint3(Disjoint1, Disjoint2): pass  # Type checker error

```

Type checkers can use knowledge of disjoint bases to detect unreachable code and determine when two types can overlap.

The corresponding runtime concept is a solid base (see [Multiple inheritance](https://docs.python.org/3/reference/compound_stmts.html#multiple-inheritance)). Classes that are solid bases at runtime can be marked with @disjoint_base in stub files. Users may also mark other classes as disjoint bases to indicate to type checkers that multiple inheritance with other disjoint bases should not be allowed.

Note that the concept of a solid base is a CPython implementation detail, and the exact set of standard library classes that are disjoint bases at runtime may change in future versions of Python.

Added in version 3.15.     @typing.type_check_only

Decorator to mark a class or function as unavailable at runtime.

## Functions and decorators   typing.cast(typ, val) (cont. 8)

This decorator is itself not available at runtime. It is mainly intended to mark classes that are defined in type stub files if an implementation returns an instance of a private class:

```
@type_check_only
class Response:  # private or not available at runtime
    code: int
    def get_header(self, name: str) -> str: ...

def fetch_response() -> Response: ...

```

Note that returning instances of private classes is not recommended. It is usually preferable to make such classes public.
