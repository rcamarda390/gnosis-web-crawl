---
title: "tempfile — Generate temporary files and directories: tempfile — Generate temporary files and directories (continued 2)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/tempfile.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use tempfile — Generate temporary files and directories: tempfile — Generate temporary files and directories (continued 2)."
relates_to:
  - by-subject/python/3/python-3-library-tempfile.md
  - by-subject/python/3/python-3-library-tempfile-3.md
---

# tempfile — Generate temporary files and directories

> Source: https://docs.python.org/3/library/tempfile.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use tempfile — Generate temporary files and directories: tempfile — Generate temporary files and directories (continued 2).

## tempfile — Generate temporary files and directories (continued 2)

The returned object is always a [file-like object](https://docs.python.org/3/glossary.html#term-file-like-object) whose file attribute is the underlying true file object. This file-like object can be used in a [with](https://docs.python.org/3/reference/compound_stmts.html#with) statement, just like a normal file. The name of the temporary file can be retrieved from the name attribute of the returned file-like object. On Unix, unlike with the TemporaryFile(), the directory entry does not get unlinked immediately after the file creation.

If delete is true (the default) and delete_on_close is true (the default), the file is deleted as soon as it is closed. If delete is true and delete_on_close is false, the file is deleted on context manager exit only, or else when the [file-like object](https://docs.python.org/3/glossary.html#term-file-like-object) is finalized. Deletion is not always guaranteed in this case (see [object.__del__()](https://docs.python.org/3/reference/datamodel.html#object.__del__)). If delete is false, the value of delete_on_close is ignored.

Therefore to use the name of the temporary file to reopen the file after closing it, either make sure not to delete the file upon closure (set the delete parameter to be false) or, in case the temporary file is created in a [with](https://docs.python.org/3/reference/compound_stmts.html#with) statement, set the delete_on_close parameter to be false. The latter approach is recommended as it provides assistance in automatic cleaning of the temporary file upon the context manager exit.

## tempfile — Generate temporary files and directories (continued 3)

Opening the temporary file again by its name while it is still open works as follows:
- On POSIX the file can always be opened again.
- On Windows, make sure that at least one of the following conditions are fulfilled:
  - delete is false
  - additional open shares delete access (e.g. by calling [os.open()](by-subject/python/3/python-3-library-os.md) with the flag O_TEMPORARY)
  - delete is true but delete_on_close is false. Note, that in this case the additional opens that do not share delete access (e.g. created via builtin [open()](https://docs.python.org/3/builtins/functions.html#open)) must be closed before exiting the context manager, else the [os.unlink()](by-subject/python/3/python-3-library-os.md) call on context manager exit will fail with a [PermissionError](https://docs.python.org/3/builtins/exceptions.html#PermissionError).

On Windows, if delete_on_close is false, and the file is created in a directory for which the user lacks delete access, then the [os.unlink()](by-subject/python/3/python-3-library-os.md) call on exit of the context manager will fail with a [PermissionError](https://docs.python.org/3/builtins/exceptions.html#PermissionError). This cannot happen when delete_on_close is true because delete access is requested by the open, which fails immediately if the requested access is not granted.

On POSIX (only), a process that is terminated abruptly with SIGKILL cannot automatically delete any NamedTemporaryFiles it created.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) tempfile.mkstemp with argument fullpath.

Changed in version 3.8: Added errors parameter.

Changed in version 3.12: Added delete_on_close parameter.     class tempfile.SpooledTemporaryFile(max_size=0, mode='w+b', buffering=-1, encoding=None, newline=None, suffix=None, prefix=None, dir=None, *, errors=None)
