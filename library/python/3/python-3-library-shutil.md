---
title: "shutil — High-level file operations"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/shutil.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use shutil — High-level file operations."
relates_to:
  - by-subject/python/3/python-3-library-shutil-2.md
---

# shutil — High-level file operations

> Source: https://docs.python.org/3/library/shutil.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use shutil — High-level file operations.

Source code: [Lib/shutil.py](https://github.com/python/cpython/tree/3.15/Lib/shutil.py)

The shutil module offers a number of high-level operations on files and collections of files. In particular, functions are provided which support file copying and removal. For operations on individual files, see also the [os](by-subject/python/3/python-3-library-os.md) module.

Warning

Even the higher-level file copying functions (shutil.copy(), shutil.copy2()) cannot copy all file metadata.

On POSIX platforms, this means that file owner and group are lost as well as ACLs. On Mac OS, the resource fork and other metadata are not used. This means that resources will be lost and file type and creator codes will not be correct. On Windows, file owners, ACLs and alternate data streams are not copied.

## Directory and files operations   shutil.copyfileobj(fsrc, fdst[, length])

Copy the contents of the [file-like object](https://docs.python.org/3/glossary.html#term-file-object) fsrc to the file-like object fdst. The integer length, if given, is the buffer size. In particular, a negative length value means to copy the data without looping over the source data in chunks; by default the data is read in chunks to avoid uncontrolled memory consumption. Note that if the current file position of the fsrc object is not 0, only the contents from the current file position to the end of the file will be copied.

copyfileobj() will not guarantee that the destination stream has been flushed on completion of the copy. If you want to read from the destination at the completion of the copy operation (for example, reading the contents of a temporary file that has been copied from a HTTP stream), you must ensure that you have called [flush()](by-subject/python/3/python-3-library-io.md) or [close()](by-subject/python/3/python-3-library-io.md) on the file-like object before attempting to read the destination file.    shutil.copyfile(src, dst, *, follow_symlinks=True)

Copy the contents (no metadata) of the file named src to a file named dst and return dst in the most efficient way possible. src and dst are [path-like objects](https://docs.python.org/3/glossary.html#term-path-like-object) or path names given as strings.

dst must be the complete target file name; look at copy() for a copy that accepts a target directory path. If src and dst specify the same file, SameFileError is raised.

The destination location must be writable; otherwise, an [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) exception will be raised. If dst already exists, it will be replaced. Special files such as character or block devices and pipes cannot be copied with this function.

If follow_symlinks is false and src is a symbolic link, a new symbolic link will be created instead of copying the file src points to.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) shutil.copyfile with arguments src, dst.
