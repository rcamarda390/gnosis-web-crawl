---
title: "os — Miscellaneous operating system interfaces: Files and Directories (cont. 17)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 17)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-27.md
  - by-subject/python/3/python-3-library-os-29.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 17).

## Files and Directories (cont. 17)

Changed in version 3.6: Accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object) for src and dst.     os.rmdir(path, *, dir_fd=None)

Remove (delete) the directory path. If the directory does not exist or is not empty, a [FileNotFoundError](https://docs.python.org/3/builtins/exceptions.html#FileNotFoundError) or an [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) is raised respectively. In order to remove whole directory trees, [shutil.rmtree()](by-subject/python/3/python-3-library-shutil.md) can be used.

This function can support paths relative to directory descriptors.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.rmdir with arguments path, dir_fd.

Changed in version 3.3: Added the dir_fd parameter.

Changed in version 3.6: Accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object).     os.scandir(path='.')

Return an iterator of os.DirEntry objects corresponding to the entries in the directory given by path. The entries are yielded in arbitrary order, and the special entries '.' and '..' are not included. If a file is removed from or added to the directory after creating the iterator, whether an entry for that file be included is unspecified.

Using scandir() instead of listdir() can significantly increase the performance of code that also needs file type or file attribute information, because os.DirEntry objects expose this information if the operating system provides it when scanning a directory. All os.DirEntry methods may perform a system call, but is_dir() and is_file() usually only require a system call for symbolic links; os.DirEntry.stat() always requires a system call on Unix but only requires one for symbolic links on Windows.

## Files and Directories (cont. 18)

path may be a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object). If path is of type bytes (directly or indirectly through the PathLike interface), the type of the name and path attributes of each os.DirEntry will be bytes; in all other circumstances, they will be of type str.

This function can also support specifying a file descriptor; the file descriptor must refer to a directory.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.scandir with argument path.

Sharing a scandir() iterator between threads will not corrupt the iterator, but it is subject to [race conditions](https://docs.python.org/3/glossary.html#term-race-condition): which entries each thread receives is unspecified, and closing the iterator while another thread is iterating ends that iteration early.

The scandir() iterator supports the [context manager](https://docs.python.org/3/glossary.html#term-context-manager) protocol and has the following method:   scandir.close()

Close the iterator and free acquired resources.

This is called automatically when the iterator is [exhausted](https://docs.python.org/3/glossary.html#term-exhausted) or garbage collected, or when an error happens during iterating. However it is advisable to call it explicitly or use the [with](https://docs.python.org/3/reference/compound_stmts.html#with) statement.

Added in version 3.6.

The following example shows a simple use of scandir() to display all the files (excluding directories) in the given path that don’t start with '.'. The entry.is_file() call will generally not make an additional system call:

```
with os.scandir(path) as it:
    for entry in it:
        if not entry.name.startswith('.') and entry.is_file():
            print(entry.name)

```

Note
