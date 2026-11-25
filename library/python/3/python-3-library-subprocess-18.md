---
title: "subprocess — Subprocess management: Converting an argument sequence to a string on Windows"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/subprocess.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use subprocess — Subprocess management: Converting an argument sequence to a string on Windows."
relates_to:
  - by-subject/python/3/python-3-library-subprocess.md
  - by-subject/python/3/python-3-library-subprocess-17.md
---

# subprocess — Subprocess management

> Source: https://docs.python.org/3/library/subprocess.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use subprocess — Subprocess management: Converting an argument sequence to a string on Windows.

## Converting an argument sequence to a string on Windows

On Windows, an args sequence is converted to a string that can be parsed using the following rules (which correspond to the rules used by the MS C runtime):
1. Arguments are delimited by white space, which is either a space or a tab.
1. A string surrounded by double quotation marks is interpreted as a single argument, regardless of white space contained within. A quoted string can be embedded in an argument.
1. A double quotation mark preceded by a backslash is interpreted as a literal double quotation mark.
1. Backslashes are interpreted literally, unless they immediately precede a double quotation mark.
1. If backslashes immediately precede a double quotation mark, every pair of backslashes is interpreted as a literal backslash. If the number of backslashes is odd, the last backslash escapes the next double quotation mark as described in rule 3.

See also  [shlex](https://docs.python.org/3/library/shlex.html#module-shlex)

Module which provides function to parse and escape command lines.

## Disable use of posix_spawn()

On Linux, subprocess defaults to using the vfork() system call internally when it is safe to do so rather than fork(). This greatly improves performance.

```
subprocess._USE_POSIX_SPAWN = False  # See CPython issue gh-NNNNNN.

```

It is safe to set this to false on any Python version. It will have no effect on older or newer versions where unsupported. Do not assume the attribute is available to read. Despite the name, a true value does not indicate the corresponding function will be used, only that it may be.

Please file issues any time you have to use these private knobs with a way to reproduce the issue you were seeing. Link to that issue from a comment in your code.

Added in version 3.8: _USE_POSIX_SPAWN
