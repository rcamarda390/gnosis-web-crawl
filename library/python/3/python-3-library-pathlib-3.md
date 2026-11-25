---
title: "pathlib — Object-oriented filesystem paths: Operators"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/pathlib.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use pathlib — Object-oriented filesystem paths: Operators."
relates_to:
  - by-subject/python/3/python-3-library-pathlib.md
  - by-subject/python/3/python-3-library-pathlib-2.md
  - by-subject/python/3/python-3-library-pathlib-4.md
---

# pathlib — Object-oriented filesystem paths

> Source: https://docs.python.org/3/library/pathlib.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use pathlib — Object-oriented filesystem paths: Operators.

## Operators

The slash operator helps create child paths, like [os.path.join()](https://docs.python.org/3/library/os.path.html#os.path.join). If the argument is an absolute path, the previous path is ignored. On Windows, the drive is not reset when the argument is a rooted relative path (e.g., r'\foo'):

```
>>> p = PurePath('/etc')
>>> p
PurePosixPath('/etc')
>>> p / 'init.d' / 'apache2'
PurePosixPath('/etc/init.d/apache2')
>>> q = PurePath('bin')
>>> '/usr' / q
PurePosixPath('/usr/bin')
>>> p / '/an_absolute_path'
PurePosixPath('/an_absolute_path')
>>> PureWindowsPath('c:/Windows', '/Program Files')
PureWindowsPath('c:/Program Files')

```

A path object can be used anywhere an object implementing [os.PathLike](by-subject/python/3/python-3-library-os.md) is accepted:

```
>>> import os
>>> p = PurePath('/etc')
>>> os.fspath(p)
'/etc'

```

The string representation of a path is the raw filesystem path itself (in native form, e.g. with backslashes under Windows), which you can pass to any function taking a file path as a string:

```
>>> p = PurePath('/etc')
>>> str(p)
'/etc'
>>> p = PureWindowsPath('c:/Program Files')
>>> str(p)
'c:\\Program Files'

```

Similarly, calling [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes) on a path gives the raw filesystem path as a bytes object, as encoded by [os.fsencode()](by-subject/python/3/python-3-library-os.md):

```
>>> bytes(p)
b'/etc'

```

Note

Calling [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes) is only recommended under Unix. Under Windows, the unicode form is the canonical representation of filesystem paths.

## Accessing individual parts

To access the individual “parts” (components) of a path, use the following property:   PurePath.parts

A tuple giving access to the path’s various components:

```
>>> p = PurePath('/usr/bin/python3')
>>> p.parts
('/', 'usr', 'bin', 'python3')

>>> p = PureWindowsPath('c:/Program Files/PSF')
>>> p.parts
('c:\\', 'Program Files', 'PSF')

```

(note how the drive and local root are regrouped in a single part)

## Methods and properties

The parent, name, stem, and suffix properties describe different parts of a path. For example, given:

```
>>> p = PurePosixPath('/srv/holy/grail.tar.gz')

```

The stem excludes only the final suffix: in this example, it includes .tar.

Pure paths provide the following methods and properties:   PurePath.parser

The implementation of the [os.path](https://docs.python.org/3/library/os.path.html#module-os.path) module used for low-level path parsing and joining: either posixpath or ntpath.

Added in version 3.13.     PurePath.drive

A string representing the drive letter or name, if any:

```
>>> PureWindowsPath('c:/Program Files/').drive
'c:'
>>> PureWindowsPath('/Program Files/').drive
''
>>> PurePosixPath('/etc').drive
''

```

UNC shares are also considered drives:

```
>>> PureWindowsPath('//host/share/foo.txt').drive
'\\\\host\\share'

```

     PurePath.root

A string representing the (local or global) root, if any:

```
>>> PureWindowsPath('c:/Program Files/').root
'\\'
>>> PureWindowsPath('c:Program Files/').root
''
>>> PurePosixPath('/etc').root
'/'

```

UNC shares always have a root:

```
>>> PureWindowsPath('//host/share').root
'\\'

```

If the path starts with more than two successive slashes, PurePosixPath collapses them:

```
>>> PurePosixPath('//etc').root
'//'
>>> PurePosixPath('///etc').root
'/'
>>> PurePosixPath('////etc').root
'/'

```

Note

This behavior conforms to The Open Group Base Specifications Issue 6, paragraph [4.11 Pathname Resolution](https://pubs.opengroup.org/onlinepubs/009695399/basedefs/xbd_chap04.html#tag_04_11):

“A pathname that begins with two successive slashes may be interpreted in an implementation-defined manner, although more than two leading slashes shall be treated as a single slash.”     PurePath.anchor

The concatenation of the drive and root:
