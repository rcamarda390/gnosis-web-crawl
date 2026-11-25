---
title: "typing — Support for type hints: Module contents"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/typing.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use typing — Support for type hints: Module contents."
relates_to:
  - by-subject/python/3/python-3-library-typing.md
  - by-subject/python/3/python-3-library-typing-8.md
  - by-subject/python/3/python-3-library-typing-10.md
---

# typing — Support for type hints

> Source: https://docs.python.org/3/library/typing.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use typing — Support for type hints: Module contents.

## Module contents

The typing module defines the following classes, functions and decorators.

## Special typing primitives

#### Special types

These can be used as types in annotations. They do not support subscription using [].   typing.Any

Special type indicating an unconstrained type.
- Every type is assignable to Any.
- Any is assignable to every type.

Changed in version 3.11: Any can now be used as a base class. This can be useful for avoiding type checker errors with classes that can duck type anywhere or are highly dynamic.     typing.AnyStr

A constrained type variable.

Definition:

```
AnyStr = TypeVar('AnyStr', str, bytes)

```

AnyStr is meant to be used for functions that may accept [str](https://docs.python.org/3/builtins/stdtypes.html#str) or [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes) arguments but cannot allow the two to mix.

For example:

```
def concat(a: AnyStr, b: AnyStr) -> AnyStr:
    return a + b

concat("foo", "bar")    # OK, output has type 'str'
concat(b"foo", b"bar")  # OK, output has type 'bytes'
concat("foo", b"bar")   # Error, cannot mix str and bytes

```

Note that, despite its name, AnyStr has nothing to do with the Any type, nor does it mean “any string”. In particular, AnyStr and str | bytes are different from each other and have different use cases:

```
# Invalid use of AnyStr:
# The type variable is used only once in the function signature,
# so cannot be "solved" by the type checker
def greet_bad(cond: bool) -> AnyStr:
    return "hi there!" if cond else b"greetings!"

# The better way of annotating this function:
def greet_proper(cond: bool) -> str | bytes:
    return "hi there!" if cond else b"greetings!"

```

Deprecated since version 3.13, will be removed in version 3.18: Deprecated in favor of the new [type parameter syntax](https://docs.python.org/3/reference/compound_stmts.html#type-params). Use class A[T: (str, bytes)]: ... instead of importing AnyStr. See [PEP 695](https://peps.python.org/pep-0695/) for more details.

## Special typing primitives (cont. 1)

In Python 3.16, AnyStr will be removed from typing.__all__, and deprecation warnings will be emitted at runtime when it is accessed or imported from typing. AnyStr will be removed from typing in Python 3.18.     typing.LiteralString

Special type that includes only literal strings.

Any string literal is compatible with LiteralString, as is another LiteralString. However, an object typed as just str is not. A string created by composing LiteralString-typed objects is also acceptable as a LiteralString.

Example:

```
def run_query(sql: LiteralString) -> None:
    ...

def caller(arbitrary_string: str, literal_string: LiteralString) -> None:
    run_query("SELECT * FROM students")  # OK
    run_query(literal_string)  # OK
    run_query("SELECT * FROM " + literal_string)  # OK
    run_query(arbitrary_string)  # type checker error
    run_query(  # type checker error
        f"SELECT * FROM students WHERE name = {arbitrary_string}"
    )

```

LiteralString is useful for sensitive APIs where arbitrary user-generated strings could generate problems. For example, the two cases above that generate type checker errors could be vulnerable to an SQL injection attack.

See [PEP 675](https://peps.python.org/pep-0675/) for more details.

Added in version 3.11.     typing.Never  typing.NoReturn

Never and NoReturn represent the [bottom type](https://en.wikipedia.org/wiki/Bottom_type), a type that has no members.

They can be used to indicate that a function never returns, such as [sys.exit()](by-subject/python/3/python-3-library-sys.md):

```
from typing import Never  # or NoReturn

def stop() -> Never:
    raise RuntimeError('no way')

```

Or to define a function that should never be called, as there are no valid arguments, such as assert_never():
