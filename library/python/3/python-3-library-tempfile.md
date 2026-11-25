---
title: "tempfile — Generate temporary files and directories"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/tempfile.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use tempfile — Generate temporary files and directories."
relates_to:
  - by-subject/python/3/python-3-library-tempfile-2.md
---

# tempfile — Generate temporary files and directories

> Source: https://docs.python.org/3/library/tempfile.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use tempfile — Generate temporary files and directories.

Source code: [Lib/tempfile.py](https://github.com/python/cpython/tree/3.15/Lib/tempfile.py)

This module creates temporary files and directories. It works on all supported platforms. TemporaryFile, NamedTemporaryFile, TemporaryDirectory, and SpooledTemporaryFile are high-level interfaces which provide automatic cleanup and can be used as [context managers](https://docs.python.org/3/glossary.html#term-context-manager). mkstemp() and mkdtemp() are lower-level functions which require manual cleanup.

All the user-callable functions and constructors take additional arguments which allow direct control over the location and name of temporary files and directories. Files names used by this module include a string of random characters which allows those files to be securely created in shared temporary directories. To maintain backward compatibility, the argument order is somewhat odd; it is recommended to use keyword arguments for clarity.

The module defines the following user-callable items:   tempfile.TemporaryFile(mode='w+b', buffering=-1, encoding=None, newline=None, suffix=None, prefix=None, dir=None, *, errors=None)

Return a [file-like object](https://docs.python.org/3/glossary.html#term-file-like-object) that can be used as a temporary storage area. The file is created securely, using the same rules as mkstemp(). It will be destroyed as soon as it is closed (including an implicit close when the object is garbage collected). Under Unix, the directory entry for the file is either not created at all or is removed immediately after the file is created. Other platforms do not support this; your code should not rely on a temporary file created using this function having or not having a visible name in the file system.

## tempfile — Generate temporary files and directories (continued 1)

The resulting object can be used as a [context manager](https://docs.python.org/3/glossary.html#term-context-manager) (see Examples). On completion of the context or destruction of the file object the temporary file will be removed from the filesystem.

The mode parameter defaults to 'w+b' so that the file created can be read and written without being closed. Binary mode is used so that it behaves consistently on all platforms without regard for the data that is stored. buffering, encoding, errors and newline are interpreted as for [open()](https://docs.python.org/3/builtins/functions.html#open).

The dir, prefix and suffix parameters have the same meaning and defaults as with mkstemp().

The returned object is a true file object on POSIX platforms. On other platforms, it is a file-like object whose file attribute is the underlying true file object.

The [os.O_TMPFILE](by-subject/python/3/python-3-library-os.md) flag is used if it is available and works (Linux-specific, requires Linux kernel 3.11 or later).

On platforms that are neither Posix nor Cygwin, TemporaryFile is an alias for NamedTemporaryFile.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) tempfile.mkstemp with argument fullpath.

Changed in version 3.5: The [os.O_TMPFILE](by-subject/python/3/python-3-library-os.md) flag is now used if available.

Changed in version 3.8: Added errors parameter.     tempfile.NamedTemporaryFile(mode='w+b', buffering=-1, encoding=None, newline=None, suffix=None, prefix=None, dir=None, delete=True, *, errors=None, delete_on_close=True)

This function operates exactly as TemporaryFile() does, except the following differences:
- This function returns a file that is guaranteed to have a visible name in the file system.
- To manage the named file, it extends the parameters of TemporaryFile() with delete and delete_on_close parameters that determine whether and how the named file should be automatically deleted.
