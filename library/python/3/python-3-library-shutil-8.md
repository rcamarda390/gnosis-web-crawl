---
title: "shutil — High-level file operations: Archiving operations"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/shutil.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use shutil — High-level file operations: Archiving operations."
relates_to:
  - by-subject/python/3/python-3-library-shutil.md
  - by-subject/python/3/python-3-library-shutil-7.md
  - by-subject/python/3/python-3-library-shutil-9.md
---

# shutil — High-level file operations

> Source: https://docs.python.org/3/library/shutil.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use shutil — High-level file operations: Archiving operations.

## Archiving operations

Added in version 3.2.

Changed in version 3.5: Added support for the xztar format.

High-level utilities to create and read compressed and archived files are also provided. They rely on the [zipfile](https://docs.python.org/3/library/zipfile.html#module-zipfile) and [tarfile](https://docs.python.org/3/library/tarfile.html#module-tarfile) modules.   shutil.make_archive(base_name, format[, root_dir[, base_dir[, verbose[, dry_run[, owner[, group[, logger] ] ] ] ] ] ])

Create an archive file (such as zip or tar) and return its name.

base_name is a string or [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object) specifying the name of the file to create, including the path, minus any format-specific extension.

format is the archive format: one of “zip” (if the [zlib](https://docs.python.org/3/library/zlib.html#module-zlib) module is available), “tar”, “gztar” (if the zlib module is available), “bztar” (if the [bz2](https://docs.python.org/3/library/bz2.html#module-bz2) module is available), “xztar” (if the [lzma](https://docs.python.org/3/library/lzma.html#module-lzma) module is available), or “zstdtar” (if the [compression.zstd](https://docs.python.org/3/library/compression.zstd.html#module-compression.zstd) module is available).

root_dir is a string or [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object) specifying a directory that will be the root directory of the archive, all paths in the archive will be relative to it; for example, we typically chdir into root_dir before creating the archive.

base_dir is a string or [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object) specifying a directory where we start archiving from; i.e. base_dir will be the common prefix of all files and directories in the archive. base_dir must be given relative to root_dir. See Archiving example with base_dir for how to use base_dir and root_dir together.

root_dir and base_dir both default to the current directory.

If dry_run is true, no archive is created, but the operations that would be executed are logged to logger.

owner and group are used when creating a tar archive. By default, uses the current owner and group.

## Archiving operations (cont. 1)

logger must be an object compatible with [PEP 282](https://peps.python.org/pep-0282/), usually an instance of [logging.Logger](by-subject/python/3/python-3-library-logging.md).

The verbose argument is unused and deprecated.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) shutil.make_archive with arguments base_name, format, root_dir, base_dir.

Note

This function is not thread-safe when custom archivers registered with register_archive_format() do not support the root_dir argument. In this case it temporarily changes the current working directory of the process to root_dir to perform archiving.

Changed in version 3.8: The modern pax (POSIX.1-2001) format is now used instead of the legacy GNU format for archives created with format="tar".

Changed in version 3.10.6: This function is now made thread-safe during creation of standard .zip and tar archives.

Changed in version 3.15: Accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object) for base_name, root_dir and base_dir.     shutil.get_archive_formats()

Return a list of supported formats for archiving. Each element of the returned sequence is a tuple (name, description).

By default shutil provides these formats:
- zip: ZIP file (if the [zlib](https://docs.python.org/3/library/zlib.html#module-zlib) module is available).
- tar: Uncompressed tar file. Uses POSIX.1-2001 pax format for new archives.
- gztar: gzip’ed tar-file (if the [zlib](https://docs.python.org/3/library/zlib.html#module-zlib) module is available).
- bztar: bzip2’ed tar-file (if the [bz2](https://docs.python.org/3/library/bz2.html#module-bz2) module is available).
- xztar: xz’ed tar-file (if the [lzma](https://docs.python.org/3/library/lzma.html#module-lzma) module is available).
- zstdtar: Zstandard compressed tar-file (if the [compression.zstd](https://docs.python.org/3/library/compression.zstd.html#module-compression.zstd) module is available).

You can register new formats or provide your own archiver for any existing formats, by using register_archive_format().    shutil.register_archive_format(name, function[, extra_args[, description] ])
