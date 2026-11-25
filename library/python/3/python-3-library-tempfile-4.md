---
title: "tempfile — Generate temporary files and directories: tempfile — Generate temporary files and directories (continued 6)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/tempfile.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use tempfile — Generate temporary files and directories: tempfile — Generate temporary files and directories (continued 6)."
relates_to:
  - by-subject/python/3/python-3-library-tempfile.md
  - by-subject/python/3/python-3-library-tempfile-3.md
  - by-subject/python/3/python-3-library-tempfile-5.md
---

# tempfile — Generate temporary files and directories

> Source: https://docs.python.org/3/library/tempfile.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use tempfile — Generate temporary files and directories: tempfile — Generate temporary files and directories (continued 6).

## tempfile — Generate temporary files and directories (continued 6)

Creates a temporary file in the most secure manner possible. There are no race conditions in the file’s creation, assuming that the platform properly implements the [os.O_EXCL](by-subject/python/3/python-3-library-os.md) flag for [os.open()](by-subject/python/3/python-3-library-os.md). The file is readable and writable only by the creating user ID. If the platform uses permission bits to indicate whether a file is executable, the file is executable by no one.

The file descriptor is [not inherited by child processes](by-subject/python/3/python-3-library-os.md).

Unlike TemporaryFile(), the user of mkstemp() is responsible for closing the file descriptor (for example, using [os.close()](by-subject/python/3/python-3-library-os.md)) and deleting the temporary file (for example, using [os.remove()](by-subject/python/3/python-3-library-os.md)).

If suffix is not None, the file name will end with that suffix, otherwise there will be no suffix. mkstemp() does not put a dot between the file name and the suffix; if you need one, put it at the beginning of suffix.

If prefix is not None, the file name will begin with that prefix; otherwise, a default prefix is used. The default is the return value of gettempprefix() or gettempprefixb(), as appropriate.

If dir is not None, the file will be created in that directory; otherwise, a default directory is used. The default directory is chosen from a platform-dependent list, but the user of the application can control the directory location by setting the TMPDIR, TEMP or TMP environment variables. There is thus no guarantee that the generated filename will have any nice properties, such as not requiring quoting when passed to external commands via os.popen().

If any of suffix, prefix, and dir are not None, they must be the same type. If they are bytes, the returned name will be bytes instead of str. If you want to force a bytes return value with otherwise default behavior, pass suffix=b''.

## tempfile — Generate temporary files and directories (continued 7)

If text is specified and true, the file is opened in text mode. Otherwise, (the default) the file is opened in binary mode.

mkstemp() returns a tuple containing an OS-level handle to an open file (as would be returned by [os.open()](by-subject/python/3/python-3-library-os.md)) and the absolute pathname of that file, in that order.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) tempfile.mkstemp with argument fullpath.

Changed in version 3.5: suffix, prefix, and dir may now be supplied in bytes in order to obtain a bytes return value. Prior to this, only str was allowed. suffix and prefix now accept and default to None to cause an appropriate default value to be used.

Changed in version 3.6: The dir parameter now accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object).     tempfile.mkdtemp(suffix=None, prefix=None, dir=None)

Creates a temporary directory in the most secure manner possible. There are no race conditions in the directory’s creation. The directory is readable, writable, and searchable only by the creating user ID.

The user of mkdtemp() is responsible for deleting the temporary directory and its contents when done with it.

The prefix, suffix, and dir arguments are the same as for mkstemp().

mkdtemp() returns the absolute pathname of the new directory.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) tempfile.mkdtemp with argument fullpath.

Changed in version 3.5: suffix, prefix, and dir may now be supplied in bytes in order to obtain a bytes return value. Prior to this, only str was allowed. suffix and prefix now accept and default to None to cause an appropriate default value to be used.

Changed in version 3.6: The dir parameter now accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object).

Changed in version 3.12: mkdtemp() now always returns an absolute path, even if dir is relative.     tempfile.gettempdir()
