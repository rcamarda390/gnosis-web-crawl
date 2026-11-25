---
title: "pathlib — Object-oriented filesystem paths: Parsing and generating URIs"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/pathlib.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use pathlib — Object-oriented filesystem paths: Parsing and generating URIs."
relates_to:
  - by-subject/python/3/python-3-library-pathlib.md
  - by-subject/python/3/python-3-library-pathlib-7.md
  - by-subject/python/3/python-3-library-pathlib-9.md
---

# pathlib — Object-oriented filesystem paths

> Source: https://docs.python.org/3/library/pathlib.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use pathlib — Object-oriented filesystem paths: Parsing and generating URIs.

## Parsing and generating URIs

Concrete path objects can be created from, and represented as, ‘file’ URIs conforming to [RFC 8089](https://datatracker.ietf.org/doc/html/rfc8089.html).

Note

File URIs are not portable across machines with different [filesystem encodings](by-subject/python/3/python-3-library-os.md).    classmethod Path.from_uri(uri)

Return a new path object from parsing a ‘file’ URI. For example:

```
>>> p = Path.from_uri('file:///etc/hosts')
PosixPath('/etc/hosts')

```

On Windows, DOS device and UNC paths may be parsed from URIs:

```
>>> p = Path.from_uri('file:///c:/windows')
WindowsPath('c:/windows')
>>> p = Path.from_uri('file://server/share')
WindowsPath('//server/share')

```

Several variant forms are supported:

```
>>> p = Path.from_uri('file:////server/share')
WindowsPath('//server/share')
>>> p = Path.from_uri('file://///server/share')
WindowsPath('//server/share')
>>> p = Path.from_uri('file:c:/windows')
WindowsPath('c:/windows')
>>> p = Path.from_uri('file:/c|/windows')
WindowsPath('c:/windows')

```

[ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) is raised if the URI does not start with file:, or the parsed path isn’t absolute.

Added in version 3.13.

Changed in version 3.14: The URL authority is discarded if it matches the local hostname. Otherwise, if the authority isn’t empty or localhost, then on Windows a UNC path is returned (as before), and on other platforms a [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) is raised.     Path.as_uri()

Represent the path as a ‘file’ URI. [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) is raised if the path isn’t absolute.

```
>>> p = PosixPath('/etc/passwd')
>>> p.as_uri()
'file:///etc/passwd'
>>> p = WindowsPath('c:/Windows')
>>> p.as_uri()
'file:///c:/Windows'

```

## Parsing and generating URIs (cont. 1)

Deprecated since version 3.14, will be removed in version 3.19: Calling this method from PurePath rather than Path is possible but deprecated. The method’s use of [os.fsencode()](by-subject/python/3/python-3-library-os.md) makes it strictly impure.

## Expanding and resolving paths   classmethod Path.home()

Return a new path object representing the user’s home directory (as returned by [os.path.expanduser()](https://docs.python.org/3/library/os.path.html#os.path.expanduser) with ~ construct). If the home directory can’t be resolved, [RuntimeError](https://docs.python.org/3/builtins/exceptions.html#RuntimeError) is raised.

```
>>> Path.home()
PosixPath('/home/antoine')

```

Added in version 3.5.     Path.expanduser()

Return a new path with expanded ~ and ~user constructs, as returned by [os.path.expanduser()](https://docs.python.org/3/library/os.path.html#os.path.expanduser). If a home directory can’t be resolved, [RuntimeError](https://docs.python.org/3/builtins/exceptions.html#RuntimeError) is raised.

```
>>> p = PosixPath('~/films/Monty Python')
>>> p.expanduser()
PosixPath('/home/eric/films/Monty Python')

```

Added in version 3.5.     classmethod Path.cwd()

Return a new path object representing the current directory (as returned by [os.getcwd()](by-subject/python/3/python-3-library-os.md)):

```
>>> Path.cwd()
PosixPath('/home/antoine/pathlib')

```

     Path.absolute()

Make the path absolute, without normalization or resolving symlinks. Returns a new path object:

```
>>> p = Path('tests')
>>> p
PosixPath('tests')
>>> p.absolute()
PosixPath('/home/antoine/pathlib/tests')

```

     Path.resolve(strict=False)

Make the path absolute, resolving any symlinks. A new path object is returned:

```
>>> p = Path()
>>> p
PosixPath('.')
>>> p.resolve()
PosixPath('/home/antoine/pathlib')

```

“..” components are also eliminated (this is the only method to do so):

```
>>> p = Path('docs/../setup.py')
>>> p.resolve()
PosixPath('/home/antoine/pathlib/setup.py')

```

If a path doesn’t exist or a symlink loop is encountered, and strict is True, [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) is raised. If strict is False, the path is resolved as far as possible and any remainder is appended without checking whether it exists.

Changed in version 3.6: The strict parameter was added (pre-3.6 behavior is strict).
