---
title: "os — Miscellaneous operating system interfaces: Files and Directories (cont. 19)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 19)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-28.md
  - by-subject/python/3/python-3-library-os-30.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 19).

## Files and Directories (cont. 19)

On Unix-based systems, scandir() uses the system’s [opendir()](https://pubs.opengroup.org/onlinepubs/009695399/functions/opendir.html) and [readdir()](https://pubs.opengroup.org/onlinepubs/009695399/functions/readdir_r.html) functions. On Windows, it uses the Win32 [FindFirstFileW](https://msdn.microsoft.com/en-us/library/windows/desktop/aa364418(v=vs.85).aspx) and [FindNextFileW](https://msdn.microsoft.com/en-us/library/windows/desktop/aa364428(v=vs.85).aspx) functions.

Added in version 3.5.

Changed in version 3.6: Added support for the [context manager](https://docs.python.org/3/glossary.html#term-context-manager) protocol and the close() method. If a scandir() iterator is neither exhausted nor explicitly closed a [ResourceWarning](https://docs.python.org/3/builtins/exceptions.html#ResourceWarning) will be emitted in its destructor.

The function accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object).

Changed in version 3.7: Added support for file descriptors on Unix.

Changed in version 3.15: os.scandir(-1) now fails with OSError(errno.EBADF) rather than listing the current directory.     class os.DirEntry

Object yielded by scandir() to expose the file path and other file attributes of a directory entry.

scandir() will provide as much of this information as possible without making additional system calls. When a stat() or lstat() system call is made, the os.DirEntry object will cache the result.

os.DirEntry instances are not intended to be stored in long-lived data structures; if you know the file metadata has changed or if a long time has elapsed since calling scandir(), call os.stat(entry.path) to fetch up-to-date information.

Because the os.DirEntry methods can make operating system calls, they may also raise [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError). If you need very fine-grained control over errors, you can catch OSError when calling one of the os.DirEntry methods and handle as appropriate.

## Files and Directories (cont. 20)

To be directly usable as a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object), os.DirEntry implements the PathLike interface.

DirEntry objects are [generic](by-subject/python/3/python-3-library-typing.md) over the type of the path ([str](https://docs.python.org/3/builtins/stdtypes.html#str) or [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes)).

Attributes and methods on a os.DirEntry instance are as follows:   name

The entry’s base filename, relative to the scandir() path argument.

The name attribute will be bytes if the scandir() path argument is of type bytes and str otherwise. Use fsdecode() to decode byte filenames.    path

The entry’s path name: equivalent to os.path.join(scandir_path, entry.name) where scandir_path is the original scandir() path argument. Apart from the filename, the path preserves the original scandir() argument. If the scandir() path argument was relative, the [path](https://docs.python.org/3/library/os.path.html#module-os.path) attribute is also relative. Changing the current working directory after creating the scandir() iterator may cause later uses of path to resolve differently. On some platforms, the constructed path may not be valid if the original scandir() argument was usable for enumeration but not for joining with the entry name. If the scandir() path argument was a file descriptor, the path attribute is the same as the name attribute.

The [path](https://docs.python.org/3/library/os.path.html#module-os.path) attribute will be bytes if the scandir() path argument is of type bytes and str otherwise. Use fsdecode() to decode byte filenames.    inode()

Return the inode number of the entry.

The result is cached on the os.DirEntry object. Use os.stat(entry.path, follow_symlinks=False).st_ino to fetch up-to-date information.

On the first, uncached call, a system call is required on Windows but not on Unix.    is_dir(*, follow_symlinks=True)
