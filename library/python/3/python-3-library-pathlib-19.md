---
title: "pathlib — Object-oriented filesystem paths: Corresponding tools (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/pathlib.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use pathlib — Object-oriented filesystem paths: Corresponding tools (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-library-pathlib.md
  - by-subject/python/3/python-3-library-pathlib-18.md
  - by-subject/python/3/python-3-library-pathlib-20.md
---

# pathlib — Object-oriented filesystem paths

> Source: https://docs.python.org/3/library/pathlib.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use pathlib — Object-oriented filesystem paths: Corresponding tools (cont. 1).

## Corresponding tools (cont. 1)

|  [os](by-subject/python/3/python-3-library-os.md) and [os.path](https://docs.python.org/3/library/os.path.html#module-os.path) |   pathlib |
|  [os.path.dirname()](https://docs.python.org/3/library/os.path.html#os.path.dirname) |   PurePath.parent |
|  [os.path.basename()](https://docs.python.org/3/library/os.path.html#os.path.basename) |   PurePath.name |
|  [os.path.splitext()](https://docs.python.org/3/library/os.path.html#os.path.splitext) |   PurePath.stem, PurePath.suffix |
|  [os.path.join()](https://docs.python.org/3/library/os.path.html#os.path.join) |   PurePath.joinpath() |
|  [os.path.isabs()](https://docs.python.org/3/library/os.path.html#os.path.isabs) |   PurePath.is_absolute() |
|  [os.path.relpath()](https://docs.python.org/3/library/os.path.html#os.path.relpath) |   PurePath.relative_to()  |
|  [os.path.expanduser()](https://docs.python.org/3/library/os.path.html#os.path.expanduser) |   Path.expanduser()  |
|  [os.path.realpath()](https://docs.python.org/3/library/os.path.html#os.path.realpath) |   Path.resolve() |
|  [os.path.abspath()](https://docs.python.org/3/library/os.path.html#os.path.abspath) |   Path.absolute()  |
|  [os.path.exists()](https://docs.python.org/3/library/os.path.html#os.path.exists) |   Path.exists() |
|  [os.path.isfile()](https://docs.python.org/3/library/os.path.html#os.path.isfile) |   Path.is_file() |
|  [os.path.isdir()](https://docs.python.org/3/library/os.path.html#os.path.isdir) |   Path.is_dir() |
|  [os.path.islink()](https://docs.python.org/3/library/os.path.html#os.path.islink) |   Path.is_symlink() |
|  [os.path.isjunction()](https://docs.python.org/3/library/os.path.html#os.path.isjunction) |   Path.is_junction() |
|  [os.path.ismount()](https://docs.python.org/3/library/os.path.html#os.path.ismount) |   Path.is_mount() |
|  [os.path.samefile()](https://docs.python.org/3/library/os.path.html#os.path.samefile) |   Path.samefile() |
|  [os.getcwd()](by-subject/python/3/python-3-library-os.md) |   Path.cwd() |
|  [os.stat()](by-subject/python/3/python-3-library-os.md) |   Path.stat() |

## Corresponding tools (cont. 2)

|  [os](by-subject/python/3/python-3-library-os.md) and [os.path](https://docs.python.org/3/library/os.path.html#module-os.path) |   pathlib |
|  [os.path.dirname()](https://docs.python.org/3/library/os.path.html#os.path.dirname) |   PurePath.parent |
|  [os.lstat()](by-subject/python/3/python-3-library-os.md) |   Path.lstat() |
|  [os.listdir()](by-subject/python/3/python-3-library-os.md) |   Path.iterdir() |
|  [os.walk()](by-subject/python/3/python-3-library-os.md) |   Path.walk()  |
|  [os.mkdir()](by-subject/python/3/python-3-library-os.md), [os.makedirs()](by-subject/python/3/python-3-library-os.md) |   Path.mkdir() |
|  [os.link()](by-subject/python/3/python-3-library-os.md) |   Path.hardlink_to() |
|  [os.symlink()](by-subject/python/3/python-3-library-os.md) |   Path.symlink_to() |
|  [os.readlink()](by-subject/python/3/python-3-library-os.md) |   Path.readlink() |
|  [os.rename()](by-subject/python/3/python-3-library-os.md) |   Path.rename() |
|  [os.replace()](by-subject/python/3/python-3-library-os.md) |   Path.replace() |
|  [os.remove()](by-subject/python/3/python-3-library-os.md), [os.unlink()](by-subject/python/3/python-3-library-os.md) |   Path.unlink() |
|  [os.rmdir()](by-subject/python/3/python-3-library-os.md) |   Path.rmdir() |
|  [os.chmod()](by-subject/python/3/python-3-library-os.md) |   Path.chmod() |
|  [os.lchmod()](by-subject/python/3/python-3-library-os.md) |   Path.lchmod() |

Footnotes    [1]

[os.path.relpath()](https://docs.python.org/3/library/os.path.html#os.path.relpath) calls [abspath()](https://docs.python.org/3/library/os.path.html#os.path.abspath) to make paths absolute and remove “..” parts, whereas PurePath.relative_to() is a lexical operation that raises [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) when its inputs’ anchors differ (e.g. if one path is absolute and the other relative.)    [2]

[os.path.expanduser()](https://docs.python.org/3/library/os.path.html#os.path.expanduser) returns the path unchanged if the home directory can’t be resolved, whereas Path.expanduser() raises [RuntimeError](https://docs.python.org/3/builtins/exceptions.html#RuntimeError).    [3]
