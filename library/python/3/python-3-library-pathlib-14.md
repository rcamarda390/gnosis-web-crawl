---
title: "pathlib — Object-oriented filesystem paths: Reading directories   Path.iterdir() (cont. 4)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/pathlib.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use pathlib — Object-oriented filesystem paths: Reading directories   Path.iterdir() (cont. 4)."
relates_to:
  - by-subject/python/3/python-3-library-pathlib.md
  - by-subject/python/3/python-3-library-pathlib-13.md
  - by-subject/python/3/python-3-library-pathlib-15.md
---

# pathlib — Object-oriented filesystem paths

> Source: https://docs.python.org/3/library/pathlib.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use pathlib — Object-oriented filesystem paths: Reading directories   Path.iterdir() (cont. 4).

## Reading directories   Path.iterdir() (cont. 4)

This next example is a simple implementation of [shutil.rmtree()](by-subject/python/3/python-3-library-shutil.md). Walking the tree bottom-up is essential as rmdir() doesn’t allow deleting a directory before it is empty:

```
# Delete everything reachable from the directory "top".
# CAUTION:  This is dangerous! For example, if top == Path('/'),
# it could delete all of your files.
for root, dirs, files in top.walk(top_down=False):
    for name in files:
        (root / name).unlink()
    for name in dirs:
        (root / name).rmdir()

```

Added in version 3.12.

## Creating files and directories   Path.touch(mode=0o666, exist_ok=True)

Create a file at this given path. If mode is given, it is combined with the process’s umask value to determine the file mode and access flags. If the file already exists, the function succeeds when exist_ok is true (and its modification time is updated to the current time), otherwise [FileExistsError](https://docs.python.org/3/builtins/exceptions.html#FileExistsError) is raised.

See also

The open(), write_text() and write_bytes() methods are often used to create files.     Path.mkdir(mode=0o777, parents=False, exist_ok=False, *, parent_mode=None)

Create a new directory at this given path. If mode is given, it is combined with the process’s umask value to determine the file mode and access flags. If the path already exists, [FileExistsError](https://docs.python.org/3/builtins/exceptions.html#FileExistsError) is raised.

If parents is true, any missing parents of this path are created as needed; they are created with the default permissions without taking mode into account (mimicking the POSIX mkdir -p command).

If parent_mode is not None, it is used as the mode for any newly-created, intermediate-level directories when parents is true. Like mode, it is combined with the process’s umask value. Otherwise, intermediate directories are created with the default permissions (also subject to the umask).

If parents is false (the default), a missing parent raises [FileNotFoundError](https://docs.python.org/3/builtins/exceptions.html#FileNotFoundError).

If exist_ok is false (the default), [FileExistsError](https://docs.python.org/3/builtins/exceptions.html#FileExistsError) is raised if the target directory already exists.

If exist_ok is true, [FileExistsError](https://docs.python.org/3/builtins/exceptions.html#FileExistsError) will not be raised unless the given path already exists in the file system and is not a directory (same behavior as the POSIX mkdir -p command).

Changed in version 3.5: The exist_ok parameter was added.

## Creating files and directories   Path.touch(mode=0o666, exist_ok=True) (cont. 1)

Added in version 3.15: The parent_mode parameter.     Path.symlink_to(target, target_is_directory=False)

Make this path a symbolic link pointing to target.

On Windows, a symlink represents either a file or a directory, and does not morph to the target dynamically. If the target is present, the type of the symlink will be created to match. Otherwise, the symlink will be created as a directory if target_is_directory is true or a file symlink (the default) otherwise. On non-Windows platforms, target_is_directory is ignored.

```
>>> p = Path('mylink')
>>> p.symlink_to('setup.py')
>>> p.resolve()
PosixPath('/home/antoine/pathlib/setup.py')
>>> p.stat().st_size
956
>>> p.lstat().st_size
8

```

Note

The order of arguments (link, target) is the reverse of [os.symlink()](by-subject/python/3/python-3-library-os.md)’s.

Changed in version 3.13: Raises UnsupportedOperation if [os.symlink()](by-subject/python/3/python-3-library-os.md) is not available. In previous versions, [NotImplementedError](https://docs.python.org/3/builtins/exceptions.html#NotImplementedError) was raised.     Path.hardlink_to(target)

Make this path a hard link to the same file as target.

Note

The order of arguments (link, target) is the reverse of [os.link()](by-subject/python/3/python-3-library-os.md)’s.

Added in version 3.10.

Changed in version 3.13: Raises UnsupportedOperation if [os.link()](by-subject/python/3/python-3-library-os.md) is not available. In previous versions, [NotImplementedError](https://docs.python.org/3/builtins/exceptions.html#NotImplementedError) was raised.
