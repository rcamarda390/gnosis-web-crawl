---
title: "shutil — High-level file operations: Querying the size of the output terminal   shutil.get_terminal_size(fallback=(colum"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/shutil.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use shutil — High-level file operations: Querying the size of the output terminal   shutil.get_terminal_size(fallback=(colum."
relates_to:
  - by-subject/python/3/python-3-library-shutil.md
  - by-subject/python/3/python-3-library-shutil-10.md
---

# shutil — High-level file operations

> Source: https://docs.python.org/3/library/shutil.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use shutil — High-level file operations: Querying the size of the output terminal   shutil.get_terminal_size(fallback=(colum.

## Querying the size of the output terminal   shutil.get_terminal_size(fallback=(columns, lines))

Get the size of the terminal window.

For each of the two dimensions, the environment variable, COLUMNS and LINES respectively, is checked. If the variable is defined and the value is a positive integer, it is used.

When COLUMNS or LINES is not defined, which is the common case, the terminal connected to [sys.__stdout__](by-subject/python/3/python-3-library-sys.md) is queried by invoking [os.get_terminal_size()](by-subject/python/3/python-3-library-os.md).

If the terminal size cannot be successfully queried, either because the system doesn’t support querying, or because we are not connected to a terminal, the value given in fallback parameter is used. fallback defaults to (80, 24) which is the default size used by many terminal emulators.

The value returned is a named tuple of type [os.terminal_size](by-subject/python/3/python-3-library-os.md).

See also: The Single UNIX Specification, Version 2, [Other Environment Variables](https://pubs.opengroup.org/onlinepubs/7908799/xbd/envvar.html#tag_002_003).

Added in version 3.3.

Changed in version 3.11: The fallback values are also used if [os.get_terminal_size()](by-subject/python/3/python-3-library-os.md) returns zeroes.
