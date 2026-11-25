---
title: "typing — Support for type hints: Introspection helpers   typing.get_type_hints(obj, globalns=None, localns=None, include"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/typing.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use typing — Support for type hints: Introspection helpers   typing.get_type_hints(obj, globalns=None, localns=None, include."
relates_to:
  - by-subject/python/3/python-3-library-typing.md
  - by-subject/python/3/python-3-library-typing-32.md
  - by-subject/python/3/python-3-library-typing-34.md
---

# typing — Support for type hints

> Source: https://docs.python.org/3/library/typing.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use typing — Support for type hints: Introspection helpers   typing.get_type_hints(obj, globalns=None, localns=None, include.

## Introspection helpers   typing.get_type_hints(obj, globalns=None, localns=None, include_extras=False, *, format=Format.VALUE)

Return a dictionary containing type hints for a function, method, module, class object, or other callable object.

This is often the same as [annotationlib.get_annotations()](https://docs.python.org/3/library/annotationlib.html#annotationlib.get_annotations), but this function makes the following changes to the annotations dictionary:
- Forward references encoded as string literals or ForwardRef objects are handled by evaluating them in globalns, localns, and (where applicable) obj’s [type parameter](https://docs.python.org/3/reference/compound_stmts.html#type-params) namespace. If globalns or localns is not given, appropriate namespace dictionaries are inferred from obj.
- None is replaced with [types.NoneType](https://docs.python.org/3/library/types.html#types.NoneType).
- If @no_type_check has been applied to obj, an empty dictionary is returned.
- If obj is a class C, the function returns a dictionary that merges annotations from C’s base classes with those on C directly. This is done by traversing [C.__mro__](https://docs.python.org/3/reference/datamodel.html#type.__mro__) and iteratively combining [annotations](https://docs.python.org/3/glossary.html#term-variable-annotation) of each base class. Annotations on classes appearing earlier in the [method resolution order](https://docs.python.org/3/glossary.html#term-method-resolution-order) always take precedence over annotations on classes appearing later in the method resolution order.
- The function recursively replaces all occurrences of Annotated[T, ...], Required[T], NotRequired[T], and ReadOnly[T] with T, unless include_extras is set to True (see Annotated for more information).

Caution

This function may execute arbitrary code contained in annotations. See [Security implications of introspecting annotations](https://docs.python.org/3/library/annotationlib.html#annotationlib-security) for more information.

Note

## Introspection helpers   typing.get_type_hints(obj, globalns=None, localns=None, include_extras=False, *, format=Format.VALUE) (cont. 1)

If [Format.VALUE](https://docs.python.org/3/library/annotationlib.html#annotationlib.Format.VALUE) is used and any forward references in the annotations of obj are not resolvable, a [NameError](https://docs.python.org/3/builtins/exceptions.html#NameError) exception is raised. For example, this can happen with names imported under if TYPE_CHECKING. More generally, any kind of exception can be raised if an annotation contains invalid Python code.

Note

Calling get_type_hints() on an instance is not supported. To retrieve annotations for an instance, call get_type_hints() on the instance’s class instead (for example, get_type_hints(type(obj))).

Changed in version 3.9: Added include_extras parameter as part of [PEP 593](https://peps.python.org/pep-0593/). See the documentation on Annotated for more information.

Changed in version 3.11: Previously, Optional[t] was added for function and method annotations if a default value equal to None was set. Now the annotation is returned unchanged.

Changed in version 3.14: Added the format parameter. See the documentation on [annotationlib.get_annotations()](https://docs.python.org/3/library/annotationlib.html#annotationlib.get_annotations) for more information.

Changed in version 3.14: Calling get_type_hints() on instances is no longer supported. Some instances were accepted in earlier versions as an undocumented implementation detail.     typing.get_origin(tp)

Get the unsubscripted version of a type: for a typing object of the form X[Y, Z, ...] return X.

If X is a typing-module alias for a builtin or [collections](by-subject/python/3/python-3-library-collections.md) class, it will be normalized to the original class. If X is an instance of ParamSpecArgs or ParamSpecKwargs, return the underlying ParamSpec. Return None for unsupported objects.

Examples:
