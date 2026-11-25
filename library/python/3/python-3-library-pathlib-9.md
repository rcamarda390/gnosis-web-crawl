---
title: "pathlib — Object-oriented filesystem paths: Expanding and resolving paths   classmethod Path.home() (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/pathlib.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use pathlib — Object-oriented filesystem paths: Expanding and resolving paths   classmethod Path.home() (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-library-pathlib.md
  - by-subject/python/3/python-3-library-pathlib-8.md
  - by-subject/python/3/python-3-library-pathlib-10.md
---

# pathlib — Object-oriented filesystem paths

> Source: https://docs.python.org/3/library/pathlib.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use pathlib — Object-oriented filesystem paths: Expanding and resolving paths   classmethod Path.home() (cont. 1).

## Expanding and resolving paths   classmethod Path.home() (cont. 1)

Changed in version 3.13: Symlink loops are treated like other errors: [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) is raised in strict mode, and no exception is raised in non-strict mode. In previous versions, [RuntimeError](https://docs.python.org/3/builtins/exceptions.html#RuntimeError) is raised no matter the value of strict.     Path.readlink()

Return the path to which the symbolic link points (as returned by [os.readlink()](by-subject/python/3/python-3-library-os.md)):

```
>>> p = Path('mylink')
>>> p.symlink_to('setup.py')
>>> p.readlink()
PosixPath('setup.py')

```

Added in version 3.9.

Changed in version 3.13: Raises UnsupportedOperation if [os.readlink()](by-subject/python/3/python-3-library-os.md) is not available. In previous versions, [NotImplementedError](https://docs.python.org/3/builtins/exceptions.html#NotImplementedError) was raised.

## Querying file type and status

Changed in version 3.8: exists(), is_dir(), is_file(), is_mount(), is_symlink(), is_block_device(), is_char_device(), is_fifo(), is_socket() now return False instead of raising an exception for paths that contain characters unrepresentable at the OS level.

Changed in version 3.14: The methods given above now return False instead of raising any [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) exception from the operating system. In previous versions, some kinds of OSError exception are raised, and others suppressed. The new behaviour is consistent with [os.path.exists()](https://docs.python.org/3/library/os.path.html#os.path.exists), [os.path.isdir()](https://docs.python.org/3/library/os.path.html#os.path.isdir), etc. Use stat() to retrieve the file status without suppressing exceptions.    Path.stat(*, follow_symlinks=True)

Return an [os.stat_result](by-subject/python/3/python-3-library-os.md) object containing information about this path, like [os.stat()](by-subject/python/3/python-3-library-os.md). The result is looked up at each call to this method.

This method normally follows symlinks; to stat a symlink add the argument follow_symlinks=False, or use lstat().

```
>>> p = Path('setup.py')
>>> p.stat().st_size
956
>>> p.stat().st_mtime
1327883547.852554

```

Changed in version 3.10: The follow_symlinks parameter was added.     Path.lstat()

Like Path.stat() but, if the path points to a symbolic link, return the symbolic link’s information rather than its target’s.    Path.exists(*, follow_symlinks=True)

Return True if the path points to an existing file or directory and False if the path is invalid, inaccessible or missing. Use Path.stat() to distinguish between these cases.
