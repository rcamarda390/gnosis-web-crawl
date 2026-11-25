---
title: "tempfile — Generate temporary files and directories: tempfile — Generate temporary files and directories (continued 4)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/tempfile.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use tempfile — Generate temporary files and directories: tempfile — Generate temporary files and directories (continued 4)."
relates_to:
  - by-subject/python/3/python-3-library-tempfile.md
  - by-subject/python/3/python-3-library-tempfile-2.md
  - by-subject/python/3/python-3-library-tempfile-4.md
---

# tempfile — Generate temporary files and directories

> Source: https://docs.python.org/3/library/tempfile.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use tempfile — Generate temporary files and directories: tempfile — Generate temporary files and directories (continued 4).

## tempfile — Generate temporary files and directories (continued 4)

This class operates exactly as TemporaryFile() does, except that data is spooled in memory until the file size exceeds max_size, or until the file’s [fileno()](by-subject/python/3/python-3-library-io.md) method is called, at which point the contents are written to disk and operation proceeds as with TemporaryFile().   rollover()

The resulting file has one additional method, rollover(), which causes the file to roll over to an on-disk file regardless of its size.

The returned object is a file-like object whose _file attribute is either an [io.BytesIO](by-subject/python/3/python-3-library-io.md) or [io.TextIOWrapper](by-subject/python/3/python-3-library-io.md) object (depending on whether binary or text mode was specified) or a true file object, depending on whether rollover() has been called. This file-like object can be used in a [with](https://docs.python.org/3/reference/compound_stmts.html#with) statement, just like a normal file.

Changed in version 3.3: the truncate method now accepts a size argument.

Changed in version 3.8: Added errors parameter.

Changed in version 3.11: Fully implements the [io.BufferedIOBase](by-subject/python/3/python-3-library-io.md) and [io.TextIOBase](by-subject/python/3/python-3-library-io.md) abstract base classes (depending on whether binary or text mode was specified).     class tempfile.TemporaryDirectory(suffix=None, prefix=None, dir=None, ignore_cleanup_errors=False, *, delete=True)

This class securely creates a temporary directory using the same rules as mkdtemp(). The resulting object can be used as a [context manager](https://docs.python.org/3/glossary.html#term-context-manager) (see Examples). On completion of the context or destruction of the temporary directory object, the newly created temporary directory and all its contents are removed from the filesystem.   name

## tempfile — Generate temporary files and directories (continued 5)

The directory name can be retrieved from the name attribute of the returned object. When the returned object is used as a [context manager](https://docs.python.org/3/glossary.html#term-context-manager), the name will be assigned to the target of the as clause in the [with](https://docs.python.org/3/reference/compound_stmts.html#with) statement, if there is one.    cleanup()

The directory can be explicitly cleaned up by calling the cleanup() method. If ignore_cleanup_errors is true, any unhandled exceptions during explicit or implicit cleanup (such as a [PermissionError](https://docs.python.org/3/builtins/exceptions.html#PermissionError) removing open files on Windows) will be ignored, and the remaining removable items deleted on a “best-effort” basis. Otherwise, errors will be raised in whatever context cleanup occurs (the cleanup() call, exiting the context manager, when the object is garbage-collected or during interpreter shutdown).

The delete parameter can be used to disable cleanup of the directory tree upon exiting the context. While it may seem unusual for a context manager to disable the action taken when exiting the context, it can be useful during debugging or when you need your cleanup behavior to be conditional based on other logic.

Warning

Cleanup is not robust against the tree being modified while it is removed. Files outside of the tree may have their permissions and file flags reset.

On systems where [shutil.rmtree.avoids_symlink_attacks](by-subject/python/3/python-3-library-shutil.md) is false, manipulating symbolic links during cleanup may cause files outside of the tree to be removed.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) tempfile.mkdtemp with argument fullpath.

Added in version 3.2.

Changed in version 3.10: Added ignore_cleanup_errors parameter.

Changed in version 3.12: Added the delete parameter.     tempfile.mkstemp(suffix=None, prefix=None, dir=None, text=False)
