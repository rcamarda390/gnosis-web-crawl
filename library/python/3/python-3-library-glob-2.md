---
title: "glob — Unix style pathname pattern expansion: glob — Unix style pathname pattern expansion (continued 2)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/glob.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use glob — Unix style pathname pattern expansion: glob — Unix style pathname pattern expansion (continued 2)."
relates_to:
  - by-subject/python/3/python-3-library-glob.md
---

# glob — Unix style pathname pattern expansion

> Source: https://docs.python.org/3/library/glob.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use glob — Unix style pathname pattern expansion: glob — Unix style pathname pattern expansion (continued 2).

## glob — Unix style pathname pattern expansion (continued 2)

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) glob.glob/2 with arguments pathname, recursive, root_dir, dir_fd.

Note

This function may return duplicate path names if pathname contains multiple “**” patterns and recursive is true.

Note

Any [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) exceptions raised from scanning the filesystem are suppressed. This includes [PermissionError](https://docs.python.org/3/builtins/exceptions.html#PermissionError) when accessing directories without read permission.

Changed in version 3.5: Support for recursive globs using “**”.

Changed in version 3.10: Added the root_dir and dir_fd parameters.

Changed in version 3.11: Added the include_hidden parameter.     glob.escape(pathname)

Escape all special characters ('?', '*' and '['). This is useful if you want to match an arbitrary literal string that may have special characters in it. Special characters in drive/UNC sharepoints are not escaped, for example on Windows escape('//?/c:/Quo vadis?.txt') returns '//?/c:/Quo vadis[?].txt'.

Added in version 3.4.     glob.translate(pathname, *, recursive=False, include_hidden=False, seps=None)

Convert the given path specification to a regular expression for use with [re.prefixmatch()](by-subject/python/3/python-3-library-re.md). The path specification can contain shell-style wildcards.

For example:

```
>>> import glob, re
>>>
>>> regex = glob.translate('**/*.txt', recursive=True, include_hidden=True)
>>> regex
'(?s:(?:.+/)?[^/]*\\.txt)\\z'
>>> reobj = re.compile(regex)
>>> reobj.prefixmatch('foo/bar/baz.txt')
<re.Match object; span=(0, 15), match='foo/bar/baz.txt'>

```

Path separators and segments are meaningful to this function, unlike [fnmatch.translate()](https://docs.python.org/3/library/fnmatch.html#fnmatch.translate). By default wildcards do not match path separators, and * pattern segments match precisely one path segment.

If recursive is true, the pattern segment “**” will match any number of path segments.

If include_hidden is true, wildcards can match path segments that start with a dot (.).

## glob — Unix style pathname pattern expansion (continued 3)

A sequence of path separators may be supplied to the seps argument. If not given, [os.sep](by-subject/python/3/python-3-library-os.md) and [altsep](by-subject/python/3/python-3-library-os.md) (if available) are used.

See also

[pathlib.PurePath.full_match()](by-subject/python/3/python-3-library-pathlib.md) and [pathlib.Path.glob()](by-subject/python/3/python-3-library-pathlib.md) methods, which call this function to implement pattern matching and globbing.

Added in version 3.13.

## Examples

Consider a directory containing the following files: 1.gif, 2.txt, card.gif and a subdirectory sub which contains only the file 3.txt. glob() will produce the following results. Notice how any leading components of the path are preserved.

```
>>> import glob
>>> glob.glob('./[0-9].*')
['./1.gif', './2.txt']
>>> glob.glob('*.gif')
['1.gif', 'card.gif']
>>> glob.glob('?.gif')
['1.gif']
>>> glob.glob('**/*.txt', recursive=True)
['2.txt', 'sub/3.txt']
>>> glob.glob('./**/', recursive=True)
['./', './sub/']

```

If the directory contains files starting with . they won’t be matched by default. For example, consider a directory containing card.gif and .card.gif:

```
>>> import glob
>>> glob.glob('*.gif')
['card.gif']
>>> glob.glob('.c*')
['.card.gif']

```

See also

The [fnmatch](https://docs.python.org/3/library/fnmatch.html#module-fnmatch) module offers shell-style filename (not path) expansion.

See also

The [pathlib](by-subject/python/3/python-3-library-pathlib.md) module offers high-level path objects.
