---
title: "pathlib — Object-oriented filesystem paths: Reading directories   Path.iterdir()"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/pathlib.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use pathlib — Object-oriented filesystem paths: Reading directories   Path.iterdir()."
relates_to:
  - by-subject/python/3/python-3-library-pathlib.md
  - by-subject/python/3/python-3-library-pathlib-11.md
  - by-subject/python/3/python-3-library-pathlib-13.md
---

# pathlib — Object-oriented filesystem paths

> Source: https://docs.python.org/3/library/pathlib.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use pathlib — Object-oriented filesystem paths: Reading directories   Path.iterdir().

## Reading directories   Path.iterdir()

When the path points to a directory, yield path objects of the directory contents:

```
>>> p = Path('docs')
>>> for child in p.iterdir(): child
...
PosixPath('docs/conf.py')
PosixPath('docs/_templates')
PosixPath('docs/make.bat')
PosixPath('docs/index.rst')
PosixPath('docs/_build')
PosixPath('docs/_static')
PosixPath('docs/Makefile')

```

The children are yielded in arbitrary order, and the special entries '.' and '..' are not included. If a file is removed from or added to the directory after creating the iterator, it is unspecified whether a path object for that file is included.

If the path is not a directory or otherwise inaccessible, [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) is raised.    Path.glob(pattern, *, case_sensitive=None, recurse_symlinks=False)

Glob the given relative pattern in the directory represented by this path, yielding all matching files (of any kind):

```
>>> sorted(Path('.').glob('*.py'))
[PosixPath('pathlib.py'), PosixPath('setup.py'), PosixPath('test_pathlib.py')]
>>> sorted(Path('.').glob('*/*.py'))
[PosixPath('docs/conf.py')]
>>> sorted(Path('.').glob('**/*.py'))
[PosixPath('build/lib/pathlib.py'),
 PosixPath('docs/conf.py'),
 PosixPath('pathlib.py'),
 PosixPath('setup.py'),
 PosixPath('test_pathlib.py')]

```

Note

The paths are returned in no particular order. If you need a specific order, sort the results.

See also

Pattern language documentation.

By default, or when the case_sensitive keyword-only argument is set to None, this method matches paths using platform-specific casing rules: typically, case-sensitive on POSIX, and case-insensitive on Windows. Set case_sensitive to True or False to override this behaviour.

By default, or when the recurse_symlinks keyword-only argument is set to False, this method follows symlinks except when expanding “**” wildcards. Set recurse_symlinks to True to always follow symlinks.

Note

## Reading directories   Path.iterdir() (cont. 1)

Any [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) exceptions raised from scanning the filesystem are suppressed. This includes [PermissionError](https://docs.python.org/3/builtins/exceptions.html#PermissionError) when accessing directories without read permission.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) pathlib.Path.glob with arguments self, pattern.

Changed in version 3.12: The case_sensitive parameter was added.

Changed in version 3.13: The recurse_symlinks parameter was added.

Changed in version 3.13: The pattern parameter accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object).

Changed in version 3.13: Any [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) exceptions raised from scanning the filesystem are suppressed. In previous versions, such exceptions are suppressed in many cases, but not all.     Path.rglob(pattern, *, case_sensitive=None, recurse_symlinks=False)

Glob the given relative pattern recursively. This is like calling Path.glob() with “**/” added in front of the pattern.

Note

The paths are returned in no particular order. If you need a specific order, sort the results.

Note

Any [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) exceptions raised from scanning the filesystem are suppressed. This includes [PermissionError](https://docs.python.org/3/builtins/exceptions.html#PermissionError) when accessing directories without read permission.

See also

Pattern language and Path.glob() documentation.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) pathlib.Path.rglob with arguments self, pattern.

Changed in version 3.12: The case_sensitive parameter was added.

Changed in version 3.13: The recurse_symlinks parameter was added.

Changed in version 3.13: The pattern parameter accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object).     Path.walk(top_down=True, on_error=None, follow_symlinks=False)

Generate the file names in a directory tree by walking the tree either top-down or bottom-up.
