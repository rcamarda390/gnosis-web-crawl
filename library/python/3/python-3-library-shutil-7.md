---
title: "shutil — High-level file operations: Platform-dependent efficient copy operations"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/shutil.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use shutil — High-level file operations: Platform-dependent efficient copy operations."
relates_to:
  - by-subject/python/3/python-3-library-shutil.md
  - by-subject/python/3/python-3-library-shutil-6.md
  - by-subject/python/3/python-3-library-shutil-8.md
---

# shutil — High-level file operations

> Source: https://docs.python.org/3/library/shutil.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use shutil — High-level file operations: Platform-dependent efficient copy operations.

## Platform-dependent efficient copy operations

Starting from Python 3.8, all functions involving a file copy (copyfile(), copy(), copy2(), copytree(), and move()) may use platform-specific “fast-copy” syscalls in order to copy the file more efficiently (see [bpo-33671](https://bugs.python.org/issue?@action=redirect&bpo=33671)). “fast-copy” means that the copying operation occurs within the kernel, avoiding the use of userspace buffers in Python as in “outfd.write(infd.read())”.

On macOS [fcopyfile](http://www.manpagez.com/man/3/copyfile/) is used to copy the file content (not metadata).

On Linux [os.copy_file_range()](by-subject/python/3/python-3-library-os.md) or [os.sendfile()](by-subject/python/3/python-3-library-os.md) is used.

On Solaris [os.sendfile()](by-subject/python/3/python-3-library-os.md) is used.

On Windows shutil.copyfile() uses a bigger default buffer size (1 MiB instead of 64 KiB) and a [memoryview()](https://docs.python.org/3/builtins/stdtypes.html#memoryview)-based variant of shutil.copyfileobj() is used, which still reads and writes in a loop. shutil.copy2() uses the native CopyFile2 call on Windows, which is the most efficient method, supports copy-on-write, and preserves metadata.

If the fast-copy operation fails and no data was written in the destination file then shutil will silently fall back to less efficient copyfileobj() function internally.

Changed in version 3.8.

Changed in version 3.14: Solaris now uses [os.sendfile()](by-subject/python/3/python-3-library-os.md).

Changed in version 3.14: Copy-on-write or server-side copy may be used internally via [os.copy_file_range()](by-subject/python/3/python-3-library-os.md) on supported Linux filesystems.

## copytree example

An example that uses the ignore_patterns() helper:

```
from shutil import copytree, ignore_patterns

copytree(source, destination, ignore=ignore_patterns('*.pyc', 'tmp*'))

```

This will copy everything except .pyc files and files or directories whose name starts with tmp.

Another example that uses the ignore argument to add a logging call:

```
from shutil import copytree
import logging

def _logpath(path, names):
    logging.info('Working in %s', path)
    return []   # nothing will be ignored

copytree(source, destination, ignore=_logpath)

```

## rmtree example

This example shows how to remove a directory tree on Windows where some of the files have their read-only bit set. It uses the onexc callback to clear the readonly bit and reattempt the remove. Any subsequent failure will propagate.

```
import os, stat
import shutil

def remove_readonly(func, path, _):
    "Clear the readonly bit and reattempt the removal"
    os.chmod(path, stat.S_IWRITE)
    func(path)

shutil.rmtree(directory, onexc=remove_readonly)

```
