---
title: "typing — Support for type hints: The type of class objects"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/typing.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use typing — Support for type hints: The type of class objects."
relates_to:
  - by-subject/python/3/python-3-library-typing.md
  - by-subject/python/3/python-3-library-typing-4.md
  - by-subject/python/3/python-3-library-typing-6.md
---

# typing — Support for type hints

> Source: https://docs.python.org/3/library/typing.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use typing — Support for type hints: The type of class objects.

## The type of class objects

A variable annotated with C may accept a value of type C. In contrast, a variable annotated with type[C] (or deprecated [typing.Type[C] ](#typing.Type)) may accept values that are classes themselves – specifically, it will accept the class object of C. For example:

```
a = 3         # Has type ``int``
b = int       # Has type ``type[int]``
c = type(a)   # Also has type ``type[int]``

```

Note that type[C] is covariant:

```
class User: ...
class ProUser(User): ...
class TeamUser(User): ...

def make_new_user(user_class: type[User]) -> User:
    # ...
    return user_class()

make_new_user(User)      # OK
make_new_user(ProUser)   # Also OK: ``type[ProUser]`` is a subtype of ``type[User]``
make_new_user(TeamUser)  # Still fine
make_new_user(User())    # Error: expected ``type[User]`` but got ``User``
make_new_user(int)       # Error: ``type[int]`` is not a subtype of ``type[User]``

```

The only legal parameters for [type](https://docs.python.org/3/builtins/functions.html#type) are classes, Any, type variables, and unions of any of these types. For example:

```
def new_non_team_user(user_class: type[BasicUser | ProUser]): ...

new_non_team_user(BasicUser)  # OK
new_non_team_user(ProUser)    # OK
new_non_team_user(TeamUser)   # Error: ``type[TeamUser]`` is not a subtype
                              # of ``type[BasicUser | ProUser]``
new_non_team_user(User)       # Also an error

```

type[Any] is equivalent to [type](https://docs.python.org/3/builtins/functions.html#type), which is the root of Python’s [metaclass hierarchy](https://docs.python.org/3/reference/datamodel.html#metaclasses).

## Annotating generators and coroutines

A generator can be annotated using the generic type [Generator[YieldType, SendType, ReturnType] ](collections.abc.html#collections.abc.Generator). For example:

```
def echo_round() -> Generator[int, float, str]:
    sent = yield 0
    while sent >= 0:
        sent = yield round(sent)
    return 'Done'

```

Note that unlike many other generic classes in the standard library, the SendType of [Generator](https://docs.python.org/3/library/collections.abc.html#collections.abc.Generator) behaves contravariantly, not covariantly or invariantly.

The SendType and ReturnType parameters default to None:

```
def infinite_stream(start: int) -> Generator[int]:
    while True:
        yield start
        start += 1

```

It is also possible to set these types explicitly:

```
def infinite_stream(start: int) -> Generator[int, None, None]:
    while True:
        yield start
        start += 1

```

Simple generators that only ever yield values can also be annotated as having a return type of either [Iterable[YieldType] ](collections.abc.html#collections.abc.Iterable) or [Iterator[YieldType] ](collections.abc.html#collections.abc.Iterator):

```
def infinite_stream(start: int) -> Iterator[int]:
    while True:
        yield start
        start += 1

```

Async generators are handled in a similar fashion, but don’t expect a ReturnType type argument ([AsyncGenerator[YieldType, SendType] ](collections.abc.html#collections.abc.AsyncGenerator)). The SendType argument defaults to None, so the following definitions are equivalent:

```
async def infinite_stream(start: int) -> AsyncGenerator[int]:
    while True:
        yield start
        start = await increment(start)

async def infinite_stream(start: int) -> AsyncGenerator[int, None]:
    while True:
        yield start
        start = await increment(start)

```
