---
title: "os — Miscellaneous operating system interfaces: Files and Directories (cont. 15)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 15)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-26.md
  - by-subject/python/3/python-3-library-os-28.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 15).

## Files and Directories (cont. 15)

Remove directories recursively. Works like rmdir() except that, if the leaf directory is successfully removed, removedirs() tries to successively remove every parent directory mentioned in path until an error is raised (which is ignored, because it generally means that a parent directory is not empty). For example, os.removedirs('foo/bar/baz') will first remove the directory 'foo/bar/baz', and then remove 'foo/bar' and 'foo' if they are empty. Raises [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) if the leaf directory could not be successfully removed.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.remove with arguments path, dir_fd.

Changed in version 3.6: Accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object).     os.rename(src, dst, *, src_dir_fd=None, dst_dir_fd=None)

Rename the file or directory src to dst. If dst exists, the operation will fail with an [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) subclass in a number of cases:

On Windows, if dst exists a [FileExistsError](https://docs.python.org/3/builtins/exceptions.html#FileExistsError) is always raised. The operation may fail if src and dst are on different filesystems. Use [shutil.move()](by-subject/python/3/python-3-library-shutil.md) to support moves to a different filesystem.

On Unix, if src is a file and dst is a directory or vice-versa, an [IsADirectoryError](https://docs.python.org/3/builtins/exceptions.html#IsADirectoryError) or a [NotADirectoryError](https://docs.python.org/3/builtins/exceptions.html#NotADirectoryError) will be raised respectively. If both are directories and dst is empty, dst will be silently replaced. If dst is a non-empty directory, an [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) is raised. If both are files, dst will be replaced silently if the user has permission. The operation may fail on some Unix flavors if src and dst are on different filesystems. If successful, the renaming will be an atomic operation (this is a POSIX requirement).

## Files and Directories (cont. 16)

This function can support specifying src_dir_fd and/or dst_dir_fd to supply paths relative to directory descriptors.

If you want cross-platform overwriting of the destination, use replace().

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.rename with arguments src, dst, src_dir_fd, dst_dir_fd.

Changed in version 3.3: Added the src_dir_fd and dst_dir_fd parameters.

Changed in version 3.6: Accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object) for src and dst.     os.renames(old, new)

Recursive directory or file renaming function. Works like rename(), except creation of any intermediate directories needed to make the new pathname good is attempted first. After the rename, directories corresponding to rightmost path segments of the old name will be pruned away using removedirs().

Note

This function can fail with the new directory structure made if you lack permissions needed to remove the leaf directory or file.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.rename with arguments src, dst, src_dir_fd, dst_dir_fd.

Changed in version 3.6: Accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object) for old and new.     os.replace(src, dst, *, src_dir_fd=None, dst_dir_fd=None)

Rename the file or directory src to dst. If dst is a non-empty directory, [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) will be raised. If dst exists and is a file, it will be replaced silently if the user has permission. The operation may fail if src and dst are on different filesystems. If successful, the renaming will be an atomic operation (this is a POSIX requirement).

This function can support specifying src_dir_fd and/or dst_dir_fd to supply paths relative to directory descriptors.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.rename with arguments src, dst, src_dir_fd, dst_dir_fd.

Added in version 3.3.
