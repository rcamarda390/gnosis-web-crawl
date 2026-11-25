---
title: "pathlib — Object-oriented filesystem paths: Methods and properties (cont. 3)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/pathlib.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use pathlib — Object-oriented filesystem paths: Methods and properties (cont. 3)."
relates_to:
  - by-subject/python/3/python-3-library-pathlib.md
  - by-subject/python/3/python-3-library-pathlib-4.md
  - by-subject/python/3/python-3-library-pathlib-6.md
---

# pathlib — Object-oriented filesystem paths

> Source: https://docs.python.org/3/library/pathlib.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use pathlib — Object-oriented filesystem paths: Methods and properties (cont. 3).

## Methods and properties (cont. 3)

Calling this method is equivalent to combining the path with each of the given pathsegments in turn:

```
>>> PurePosixPath('/etc').joinpath('passwd')
PurePosixPath('/etc/passwd')
>>> PurePosixPath('/etc').joinpath(PurePosixPath('passwd'))
PurePosixPath('/etc/passwd')
>>> PurePosixPath('/etc').joinpath('init.d', 'apache2')
PurePosixPath('/etc/init.d/apache2')
>>> PureWindowsPath('c:').joinpath('/Program Files')
PureWindowsPath('c:/Program Files')

```

     PurePath.full_match(pattern, *, case_sensitive=None)

Match this path against the provided glob-style pattern. Return True if matching is successful, False otherwise. For example:

```
>>> PurePath('a/b.py').full_match('a/*.py')
True
>>> PurePath('a/b.py').full_match('*.py')
False
>>> PurePath('/a/b/c.py').full_match('**/*.py')
True
>>> PurePath('/a/b/c.py').full_match('/a/**')
True

```

Patterns ending in “/”, as in the example above, may surprise when passed to full_match. Even though “” can match 0 segments, “.../” requires a separator to match. Hence “/a/” does not match path “/a”. Since PurePath drops trailing slashes, this pattern also does not match “/a/”.

```
>>> PurePath('/a').full_match('/a/**')
False
>>> PurePath('/a/').full_match('/a/**')
False

```

See also

Pattern language documentation.

As with other methods, case-sensitivity follows platform defaults:

```
>>> PurePosixPath('b.py').full_match('*.PY')
False
>>> PureWindowsPath('b.py').full_match('*.PY')
True

```

Set case_sensitive to True or False to override this behaviour.

Added in version 3.13.     PurePath.match(pattern, *, case_sensitive=None)

Match this path against the provided non-recursive glob-style pattern. Return True if matching is successful, False otherwise.

## Methods and properties (cont. 4)

This method is similar to full_match(), but empty patterns aren’t allowed ([ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) is raised), the recursive wildcard “**” isn’t supported (it acts like non-recursive “*”), and if a relative pattern is provided, then matching is done from the right:

```
>>> PurePath('a/b.py').match('*.py')
True
>>> PurePath('/a/b/c.py').match('b/*.py')
True
>>> PurePath('/a/b/c.py').match('a/*.py')
False

```

Changed in version 3.12: The pattern parameter accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object).

Changed in version 3.12: The case_sensitive parameter was added.     PurePath.relative_to(other, walk_up=False)

Compute a version of this path relative to the path represented by other. If it’s impossible, [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) is raised:

```
>>> p = PurePosixPath('/etc/passwd')
>>> p.relative_to('/')
PurePosixPath('etc/passwd')
>>> p.relative_to('/etc')
PurePosixPath('passwd')
>>> p.relative_to('/usr')
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "pathlib.py", line 941, in relative_to
    raise ValueError(error_message.format(str(self), str(formatted)))
ValueError: '/etc/passwd' is not in the subpath of '/usr' OR one path is relative and the other is absolute.

```

When walk_up is false (the default), the path must start with other. When the argument is true, .. entries may be added to form the relative path. In all other cases, such as the paths referencing different drives, [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) is raised.:
