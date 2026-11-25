---
title: "pathlib — Object-oriented filesystem paths: Comparison to the os and os.path modules"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/pathlib.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use pathlib — Object-oriented filesystem paths: Comparison to the os and os.path modules."
relates_to:
  - by-subject/python/3/python-3-library-pathlib.md
  - by-subject/python/3/python-3-library-pathlib-17.md
  - by-subject/python/3/python-3-library-pathlib-19.md
---

# pathlib — Object-oriented filesystem paths

> Source: https://docs.python.org/3/library/pathlib.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use pathlib — Object-oriented filesystem paths: Comparison to the os and os.path modules.

## Comparison to the os and os.path modules

pathlib implements path operations using PurePath and Path objects, and so it’s said to be object-oriented. On the other hand, the [os](by-subject/python/3/python-3-library-os.md) and [os.path](https://docs.python.org/3/library/os.path.html#module-os.path) modules supply functions that work with low-level str and bytes objects, which is a more procedural approach. Some users consider the object-oriented style to be more readable.

Many functions in [os](by-subject/python/3/python-3-library-os.md) and [os.path](https://docs.python.org/3/library/os.path.html#module-os.path) support bytes paths and [paths relative to directory descriptors](by-subject/python/3/python-3-library-os.md). These features aren’t available in pathlib.

Python’s str and bytes types, and portions of the [os](by-subject/python/3/python-3-library-os.md) and [os.path](https://docs.python.org/3/library/os.path.html#module-os.path) modules, are written in C and are very speedy. pathlib is written in pure Python and is often slower, but rarely slow enough to matter.

pathlib’s path normalization is slightly more opinionated and consistent than [os.path](https://docs.python.org/3/library/os.path.html#module-os.path). For example, whereas [os.path.abspath()](https://docs.python.org/3/library/os.path.html#os.path.abspath) eliminates “..” segments from a path, which may change its meaning if symlinks are involved, Path.absolute() preserves these segments for greater safety.

pathlib’s path normalization may render it unsuitable for some applications:
1. pathlib normalizes Path("my_folder/") to Path("my_folder"), which changes a path’s meaning when supplied to various operating system APIs and command-line utilities. Specifically, the absence of a trailing separator may allow the path to be resolved as either a file or directory, rather than a directory only.
1. pathlib normalizes Path("./my_program") to Path("my_program"), which changes a path’s meaning when used as an executable search path, such as in a shell or when spawning a child process. Specifically, the absence of a separator in the path may force it to be looked up in PATH rather than the current directory.

## Comparison to the os and os.path modules (cont. 1)

As a consequence of these differences, pathlib is not a drop-in replacement for [os.path](https://docs.python.org/3/library/os.path.html#module-os.path).

## Corresponding tools

Below is a table mapping various [os](by-subject/python/3/python-3-library-os.md) functions to their corresponding PurePath/Path equivalent.
