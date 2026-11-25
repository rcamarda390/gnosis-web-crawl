---
title: "shutil — High-level file operations: Directory and files operations   shutil.copyfileobj(fsrc, fdst[, length]) (cont. 3)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/shutil.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use shutil — High-level file operations: Directory and files operations   shutil.copyfileobj(fsrc, fdst[, length]) (cont. 3)."
relates_to:
  - by-subject/python/3/python-3-library-shutil.md
  - by-subject/python/3/python-3-library-shutil-2.md
  - by-subject/python/3/python-3-library-shutil-4.md
---

# shutil — High-level file operations

> Source: https://docs.python.org/3/library/shutil.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use shutil — High-level file operations: Directory and files operations   shutil.copyfileobj(fsrc, fdst[, length]) (cont. 3).

## Directory and files operations   shutil.copyfileobj(fsrc, fdst[, length]) (cont. 3)

Copies the file src to the file or directory dst. src and dst should be [path-like objects](https://docs.python.org/3/glossary.html#term-path-like-object) or strings. If dst specifies a directory, the file will be copied into dst using the base filename from src. If dst specifies a file that already exists, it will be replaced. Returns the path to the newly created file.

If follow_symlinks is false, and src is a symbolic link, dst will be created as a symbolic link. If follow_symlinks is true and src is a symbolic link, dst will be a copy of the file src refers to.

copy() copies the file data and the file’s permission mode (see [os.chmod()](by-subject/python/3/python-3-library-os.md)). Other metadata, like the file’s creation and modification times, is not preserved. To preserve all file metadata from the original, use copy2() instead.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) shutil.copyfile with arguments src, dst.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) shutil.copymode with arguments src, dst.

Changed in version 3.3: Added follow_symlinks argument. Now returns path to the newly created file.

Changed in version 3.8: Platform-specific fast-copy syscalls may be used internally in order to copy the file more efficiently. See Platform-dependent efficient copy operations section.     shutil.copy2(src, dst, *, follow_symlinks=True)

Identical to copy() except that copy2() also attempts to preserve file metadata.

When follow_symlinks is false, and src is a symbolic link, copy2() attempts to copy all metadata from the src symbolic link to the newly created dst symbolic link. However, this functionality is not available on all platforms. On platforms where some or all of this functionality is unavailable, copy2() will preserve all the metadata it can; copy2() never raises an exception because it cannot preserve file metadata.

## Directory and files operations   shutil.copyfileobj(fsrc, fdst[, length]) (cont. 4)

copy2() uses copystat() to copy the file metadata. Please see copystat() for more information about platform support for modifying symbolic link metadata.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) shutil.copyfile with arguments src, dst.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) shutil.copystat with arguments src, dst.

Changed in version 3.3: Added follow_symlinks argument, try to copy extended file system attributes too (currently Linux only). Now returns path to the newly created file.

Changed in version 3.8: Platform-specific fast-copy syscalls may be used internally in order to copy the file more efficiently. See Platform-dependent efficient copy operations section.     shutil.ignore_patterns(*patterns)

This factory function creates a function that can be used as a callable for copytree()'s ignore argument, ignoring files and directories that match one of the glob-style patterns provided. See the example below.    shutil.copytree(src, dst, symlinks=False, ignore=None, copy_function=copy2, ignore_dangling_symlinks=False, dirs_exist_ok=False)

Recursively copy an entire directory tree rooted at src to a directory named dst and return the destination directory. All intermediate directories needed to contain dst will also be created by default.

Permissions and times of directories are copied with copystat(), individual files are copied using copy2().

If symlinks is true, symbolic links in the source tree are represented as symbolic links in the new tree and the metadata of the original links will be copied as far as the platform allows; if false or omitted, the contents and metadata of the linked files are copied to the new tree.
