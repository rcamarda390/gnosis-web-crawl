---
title: "tempfile — Generate temporary files and directories: Deprecated functions and variables"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/tempfile.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use tempfile — Generate temporary files and directories: Deprecated functions and variables."
relates_to:
  - by-subject/python/3/python-3-library-tempfile.md
  - by-subject/python/3/python-3-library-tempfile-5.md
---

# tempfile — Generate temporary files and directories

> Source: https://docs.python.org/3/library/tempfile.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use tempfile — Generate temporary files and directories: Deprecated functions and variables.

## Deprecated functions and variables

A historical way to create temporary files was to first generate a file name with the mktemp() function and then create a file using this name. Unfortunately this is not secure, because a different process may create a file with this name in the time between the call to mktemp() and the subsequent attempt to create the file by the first process. The solution is to combine the two steps and create the file immediately. This approach is used by mkstemp() and the other functions described above.   tempfile.mktemp(suffix='', prefix='tmp', dir=None)

Deprecated since version 2.3: Use mkstemp() instead.

Return an absolute pathname of a file that did not exist at the time the call is made. The prefix, suffix, and dir arguments are similar to those of mkstemp(), except that bytes file names, suffix=None and prefix=None are not supported.

Warning

Use of this function may introduce a security hole in your program. By the time you get around to doing anything with the file name it returns, someone else may have beaten you to the punch. mktemp() usage can be replaced easily with NamedTemporaryFile(), passing it the delete=False parameter:

```
>>> f = NamedTemporaryFile(delete=False)
>>> f.name
'/tmp/tmptjujjt'
>>> f.write(b"Hello World!\n")
13
>>> f.close()
>>> os.unlink(f.name)
>>> os.path.exists(f.name)
False

```
