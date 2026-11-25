---
title: "pathlib — Object-oriented filesystem paths: Copying, moving and deleting   Path.copy(target, *, follow_symlinks=True, pr"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/pathlib.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use pathlib — Object-oriented filesystem paths: Copying, moving and deleting   Path.copy(target, *, follow_symlinks=True, pr."
relates_to:
  - by-subject/python/3/python-3-library-pathlib.md
  - by-subject/python/3/python-3-library-pathlib-14.md
  - by-subject/python/3/python-3-library-pathlib-16.md
---

# pathlib — Object-oriented filesystem paths

> Source: https://docs.python.org/3/library/pathlib.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use pathlib — Object-oriented filesystem paths: Copying, moving and deleting   Path.copy(target, *, follow_symlinks=True, pr.

## Copying, moving and deleting   Path.copy(target, *, follow_symlinks=True, preserve_metadata=False)

Copy this file or directory tree to the given target, and return a new Path instance pointing to target.

If the source is a file, the target will be replaced if it is an existing file. If the source is a symlink and follow_symlinks is true (the default), the symlink’s target is copied. Otherwise, the symlink is recreated at the destination.

If preserve_metadata is false (the default), only directory structures and file data are guaranteed to be copied. Set preserve_metadata to true to ensure that file and directory permissions, flags, last access and modification times, and extended attributes are copied where supported. This argument has no effect when copying files on Windows (where metadata is always preserved).

Note

Where supported by the operating system and file system, this method performs a lightweight copy, where data blocks are only copied when modified. This is known as copy-on-write.

Added in version 3.14.     Path.copy_into(target_dir, *, follow_symlinks=True, preserve_metadata=False)

Copy this file or directory tree into the given target_dir, which should be an existing directory. Other arguments are handled identically to Path.copy(). Returns a new Path instance pointing to the copy.

Added in version 3.14.     Path.rename(target)

Rename this file or directory to the given target, and return a new Path instance pointing to target. On Unix, if target exists and is a file, it will be replaced silently if the user has permission. On Windows, if target exists, [FileExistsError](https://docs.python.org/3/builtins/exceptions.html#FileExistsError) will be raised. target can be either a string or another path object:

```
>>> p = Path('foo')
>>> p.open('w').write('some text')
9
>>> target = Path('bar')
>>> p.rename(target)
PosixPath('bar')
>>> target.open().read()
'some text'

```

The target path may be absolute or relative. Relative paths are interpreted relative to the current working directory, not the directory of the Path object.

## Copying, moving and deleting   Path.copy(target, *, follow_symlinks=True, preserve_metadata=False) (cont. 1)

It is implemented in terms of [os.rename()](by-subject/python/3/python-3-library-os.md) and gives the same guarantees.

Changed in version 3.8: Added return value, return the new Path instance.     Path.replace(target)

Rename this file or directory to the given target, and return a new Path instance pointing to target. If target points to an existing file or empty directory, it will be unconditionally replaced.

The target path may be absolute or relative. Relative paths are interpreted relative to the current working directory, not the directory of the Path object.

Changed in version 3.8: Added return value, return the new Path instance.     Path.move(target)

Move this file or directory tree to the given target, and return a new Path instance pointing to target.

If the target doesn’t exist it will be created. If both this path and the target are existing files, then the target is overwritten. If both paths point to the same file or directory, or the target is a non-empty directory, then [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) is raised.

If both paths are on the same filesystem, the move is performed with [os.replace()](by-subject/python/3/python-3-library-os.md). Otherwise, this path is copied (preserving metadata and symlinks) and then deleted.

Added in version 3.14.     Path.move_into(target_dir)

Move this file or directory tree into the given target_dir, which should be an existing directory. Returns a new Path instance pointing to the moved path.

Added in version 3.14.     Path.unlink(missing_ok=False)

Remove this file or symbolic link. If the path points to a directory, use Path.rmdir() instead.

If missing_ok is false (the default), [FileNotFoundError](https://docs.python.org/3/builtins/exceptions.html#FileNotFoundError) is raised if the path does not exist.

If missing_ok is true, [FileNotFoundError](https://docs.python.org/3/builtins/exceptions.html#FileNotFoundError) exceptions will be ignored (same behavior as the POSIX rm -f command).
