---
title: "collections — Container datatypes: ChainMap objects (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/collections.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use collections — Container datatypes: ChainMap objects (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-library-collections.md
  - by-subject/python/3/python-3-library-collections-3.md
---

# collections — Container datatypes

> Source: https://docs.python.org/3/library/collections.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use collections — Container datatypes: ChainMap objects (cont. 1).

## ChainMap objects (cont. 1)

Returns a new ChainMap containing a new map followed by all of the maps in the current instance. If m is specified, it becomes the new map at the front of the list of mappings; if not specified, an empty dict is used, so that a call to d.new_child() is equivalent to: ChainMap({}, *d.maps). If any keyword arguments are specified, they update passed map or new empty dict. This method is used for creating subcontexts that can be updated without altering values in any of the parent mappings.

Changed in version 3.4: The optional m parameter was added.

Changed in version 3.10: Keyword arguments support was added.     parents

Property returning a new ChainMap containing all of the maps in the current instance except the first one. This is useful for skipping the first map in the search. Use cases are similar to those for the [nonlocal](https://docs.python.org/3/reference/simple_stmts.html#nonlocal) keyword used in [nested scopes](https://docs.python.org/3/glossary.html#term-nested-scope). The use cases also parallel those for the built-in [super()](https://docs.python.org/3/builtins/functions.html#super) function. A reference to d.parents is equivalent to: ChainMap(*d.maps[1:]).

Note, the iteration order of a ChainMap is determined by scanning the mappings last to first:

```
>>> baseline = {'music': 'bach', 'art': 'rembrandt'}
>>> adjustments = {'art': 'van gogh', 'opera': 'carmen'}
>>> list(ChainMap(adjustments, baseline))
['music', 'art', 'opera']

```

This gives the same ordering as a series of [dict.update()](https://docs.python.org/3/builtins/stdtypes.html#dict.update) calls starting with the last mapping:

```
>>> combined = baseline.copy()
>>> combined.update(adjustments)
>>> list(combined)
['music', 'art', 'opera']

```

Changed in version 3.9: Added support for | and |= operators, specified in [PEP 584](https://peps.python.org/pep-0584/).

## ChainMap objects (cont. 2)

See also
- The [MultiContext class](https://github.com/enthought/codetools/blob/4.0.0/codetools/contexts/multi_context.py) in the Enthought [CodeTools package](https://github.com/enthought/codetools) has options to support writing to any mapping in the chain.
- Django’s [Context class](https://github.com/django/django/blob/main/django/template/context.py) for templating is a read-only chain of mappings. It also features pushing and popping of contexts similar to the new_child() method and the parents property.
- The [Nested Contexts recipe](https://code.activestate.com/recipes/577434-nested-contexts-a-chain-of-mapping-objects/) has options to control whether writes and other mutations apply only to the first mapping or to any mapping in the chain.
- A [greatly simplified read-only version of Chainmap](https://code.activestate.com/recipes/305268/).
