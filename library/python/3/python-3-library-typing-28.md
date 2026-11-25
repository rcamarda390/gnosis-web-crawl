---
title: "typing — Support for type hints: Protocols"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/typing.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use typing — Support for type hints: Protocols."
relates_to:
  - by-subject/python/3/python-3-library-typing.md
  - by-subject/python/3/python-3-library-typing-27.md
  - by-subject/python/3/python-3-library-typing-29.md
---

# typing — Support for type hints

> Source: https://docs.python.org/3/library/typing.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use typing — Support for type hints: Protocols.

## Protocols

The following protocols are provided by the typing module. All are decorated with @runtime_checkable.   class typing.SupportsAbs

A protocol with one abstract method __abs__ that is covariant in its return type.    class typing.SupportsBytes

A protocol with one abstract method __bytes__.    class typing.SupportsComplex

A protocol with one abstract method __complex__.    class typing.SupportsFloat

A protocol with one abstract method __float__.    class typing.SupportsIndex

A protocol with one abstract method __index__.

Added in version 3.8.     class typing.SupportsInt

A protocol with one abstract method __int__.    class typing.SupportsRound

A protocol with one abstract method __round__ that is covariant in its return type.

## ABCs and Protocols for working with I/O   class typing.IO[AnyStr]  class typing.TextIO  class typing.BinaryIO

Generic class IO[AnyStr] and its subclasses TextIO(IO[str]) and BinaryIO(IO[bytes]) represent the types of I/O streams such as returned by [open()](https://docs.python.org/3/builtins/functions.html#open). Please note that these classes are not protocols, and their interface is fairly broad.

The protocols [io.Reader](by-subject/python/3/python-3-library-io.md) and [io.Writer](by-subject/python/3/python-3-library-io.md) offer a simpler alternative for argument types, when only the read() or write() methods are accessed, respectively:

```
def read_and_write(reader: Reader[str], writer: Writer[bytes]):
    data = reader.read()
    writer.write(data.encode())

```

Also consider using [collections.abc.Iterable](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable) for iterating over the lines of an input stream:

```
def read_config(stream: Iterable[str]):
    for line in stream:
        ...

```

## Functions and decorators   typing.cast(typ, val)

Cast a value to a type.

This returns the value unchanged. To the type checker this signals that the return value has the designated type, but at runtime we intentionally don’t check anything (we want this to be as fast as possible).    typing.assert_type(val, typ, /)

Ask a static type checker to confirm that val has an inferred type of typ.

At runtime this does nothing: it returns the first argument unchanged with no checks or side effects, no matter the actual type of the argument.

When a static type checker encounters a call to assert_type(), it emits an error if the value is not of the specified type:

```
def greet(name: str) -> None:
    assert_type(name, str)  # OK, inferred type of `name` is `str`
    assert_type(name, int)  # type checker error

```

This function is useful for ensuring the type checker’s understanding of a script is in line with the developer’s intentions:

```
def complex_function(arg: object):
    # Do some complex type-narrowing logic,
    # after which we hope the inferred type will be `int`
    ...
    # Test whether the type checker correctly understands our function
    assert_type(arg, int)

```

Added in version 3.11.     typing.assert_never(arg, /)

Ask a static type checker to confirm that a line of code is unreachable.

Example:

```
def int_or_str(arg: int | str) -> None:
    match arg:
        case int():
            print("It's an int")
        case str():
            print("It's a str")
        case _ as unreachable:
            assert_never(unreachable)

```

Here, the annotations allow the type checker to infer that the last case can never execute, because arg is either an [int](https://docs.python.org/3/builtins/functions.html#int) or a [str](https://docs.python.org/3/builtins/stdtypes.html#str), and both options are covered by earlier cases.
