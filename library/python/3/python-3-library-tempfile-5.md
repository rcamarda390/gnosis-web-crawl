---
title: "tempfile — Generate temporary files and directories: tempfile — Generate temporary files and directories (continued 8)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/tempfile.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use tempfile — Generate temporary files and directories: tempfile — Generate temporary files and directories (continued 8)."
relates_to:
  - by-subject/python/3/python-3-library-tempfile.md
  - by-subject/python/3/python-3-library-tempfile-4.md
  - by-subject/python/3/python-3-library-tempfile-6.md
---

# tempfile — Generate temporary files and directories

> Source: https://docs.python.org/3/library/tempfile.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use tempfile — Generate temporary files and directories: tempfile — Generate temporary files and directories (continued 8).

## tempfile — Generate temporary files and directories (continued 8)

Return the name of the directory used for temporary files. This defines the default value for the dir argument to all functions in this module.

Python searches a standard list of directories to find one which the calling user can create files in. The list is:
1. The directory named by the TMPDIR environment variable.
1. The directory named by the TEMP environment variable.
1. The directory named by the TMP environment variable.
1. A platform-specific location:
  - On Windows, the directories %USERPROFILE%\AppData\Local\Temp, %SYSTEMROOT%\Temp, C:\TEMP, C:\TMP, \TEMP, and \TMP, in that order.
  - On all other platforms, the directories /tmp, /var/tmp, and /usr/tmp, in that order.
1. As a last resort, the current working directory.

The result of this search is cached, see the description of tempdir below.

Changed in version 3.10: Always returns a str. Previously it would return any tempdir value regardless of type so long as it was not None.     tempfile.gettempdirb()

Same as gettempdir() but the return value is in bytes.

Added in version 3.5.     tempfile.gettempprefix()

Return the filename prefix used to create temporary files. This does not contain the directory component.    tempfile.gettempprefixb()

Same as gettempprefix() but the return value is in bytes.

Added in version 3.5.

The module uses a global variable to store the name of the directory used for temporary files returned by gettempdir(). It can be set directly to override the selection process, but this is discouraged. All functions in this module take a dir argument which can be used to specify the directory. This is the recommended approach that does not surprise other unsuspecting code by changing global API behavior.   tempfile.tempdir

## tempfile — Generate temporary files and directories (continued 9)

When set to a value other than None, this variable defines the default value for the dir argument to the functions defined in this module, including its type, bytes or str. It cannot be a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object).

If tempdir is None (the default) at any call to any of the above functions except gettempprefix() it is initialized following the algorithm described in gettempdir().

Note

Beware that if you set tempdir to a bytes value, there is a nasty side effect: The global default return type of mkstemp() and mkdtemp() changes to bytes when no explicit prefix, suffix, or dir arguments of type str are supplied. Please do not write code expecting or depending on this. This awkward behavior is maintained for compatibility with the historical implementation.

## Examples

Here are some examples of typical usage of the tempfile module:

```
>>> import tempfile

# create a temporary file and write some data to it
>>> fp = tempfile.TemporaryFile()
>>> fp.write(b'Hello world!')
# read data from file
>>> fp.seek(0)
>>> fp.read()
b'Hello world!'
# close the file, it will be removed
>>> fp.close()

# create a temporary file using a context manager
>>> with tempfile.TemporaryFile() as fp:
...     fp.write(b'Hello world!')
...     fp.seek(0)
...     fp.read()
b'Hello world!'
>>>
# file is now closed and removed

# create a temporary file using a context manager
# close the file, use the name to open the file again
>>> with tempfile.NamedTemporaryFile(delete_on_close=False) as fp:
...     fp.write(b'Hello world!')
...     fp.close()
... # the file is closed, but not removed
... # open the file again by using its name
...     with open(fp.name, mode='rb') as f:
...         f.read()
b'Hello world!'
>>>
# file is now removed

# create a temporary directory using the context manager
>>> with tempfile.TemporaryDirectory() as tmpdirname:
...     print('created temporary directory', tmpdirname)
>>>
# directory and contents have been removed

```
