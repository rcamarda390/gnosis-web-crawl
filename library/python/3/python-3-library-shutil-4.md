---
title: "shutil — High-level file operations: Directory and files operations   shutil.copyfileobj(fsrc, fdst[, length]) (cont. 5)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/shutil.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use shutil — High-level file operations: Directory and files operations   shutil.copyfileobj(fsrc, fdst[, length]) (cont. 5)."
relates_to:
  - by-subject/python/3/python-3-library-shutil.md
  - by-subject/python/3/python-3-library-shutil-3.md
  - by-subject/python/3/python-3-library-shutil-5.md
---

# shutil — High-level file operations

> Source: https://docs.python.org/3/library/shutil.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use shutil — High-level file operations: Directory and files operations   shutil.copyfileobj(fsrc, fdst[, length]) (cont. 5).

## Directory and files operations   shutil.copyfileobj(fsrc, fdst[, length]) (cont. 5)

When symlinks is false, if the file pointed to by the symlink doesn’t exist, an exception will be added in the list of errors raised in an Error exception at the end of the copy process. You can set the optional ignore_dangling_symlinks flag to true if you want to silence this exception. Notice that this option has no effect on platforms that don’t support [os.symlink()](by-subject/python/3/python-3-library-os.md).

If ignore is given, it must be a callable that will receive as its arguments the directory being visited by copytree(), and a list of its contents, as returned by [os.listdir()](by-subject/python/3/python-3-library-os.md). Since copytree() is called recursively, the ignore callable will be called once for each directory that is copied. The callable must return a sequence of directory and file names relative to the current directory (i.e. a subset of the items in its second argument); these names will then be ignored in the copy process. ignore_patterns() can be used to create such a callable that ignores names based on glob-style patterns.

If exception(s) occur, an Error is raised with a list of reasons.

If copy_function is given, it must be a callable that will be used to copy each file. It will be called with the source path and the destination path as arguments. By default, copy2() is used, but any function that supports the same signature (like copy()) can be used.

If dirs_exist_ok is false (the default) and dst already exists, a [FileExistsError](https://docs.python.org/3/builtins/exceptions.html#FileExistsError) is raised. If dirs_exist_ok is true, the copying operation will continue if it encounters existing directories, and files within the dst tree will be overwritten by corresponding files from the src tree.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) shutil.copytree with arguments src, dst.

## Directory and files operations   shutil.copyfileobj(fsrc, fdst[, length]) (cont. 6)

Changed in version 3.2: Added the copy_function argument to be able to provide a custom copy function. Added the ignore_dangling_symlinks argument to silence dangling symlinks errors when symlinks is false.

Changed in version 3.3: Copy metadata when symlinks is false. Now returns dst.

Changed in version 3.8: Platform-specific fast-copy syscalls may be used internally in order to copy the file more efficiently. See Platform-dependent efficient copy operations section.

Changed in version 3.8: Added the dirs_exist_ok parameter.     shutil.rmtree(path, ignore_errors=False, onerror=None, *, onexc=None, dir_fd=None)

Delete an entire directory tree; path must point to a directory (but not a symbolic link to a directory). If ignore_errors is true, errors resulting from failed removals will be ignored; if false or omitted, such errors are handled by calling a handler specified by onexc or onerror or, if both are omitted, exceptions are propagated to the caller.

If path is a symbolic link to a directory followed by a trailing path separator, such as 'link/', the operating system resolves the link, so rmtree() deletes the contents of the directory it points to and then fails to remove path itself. [pathlib.Path](by-subject/python/3/python-3-library-pathlib.md) strips trailing separators, so rmtree(Path('link/')) refuses the link as usual.

This function can support [paths relative to directory descriptors](by-subject/python/3/python-3-library-os.md).

Note

On platforms that support the necessary fd-based functions a symlink attack resistant version of rmtree() is used by default. On other platforms, the rmtree() implementation is susceptible to a symlink attack: given proper timing and circumstances, attackers can manipulate symlinks on the filesystem to delete files they wouldn’t be able to access otherwise. Applications can use the rmtree.avoids_symlink_attacks function attribute to determine which case applies.
