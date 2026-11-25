---
title: "shutil — High-level file operations: Archiving operations (cont. 2)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/shutil.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use shutil — High-level file operations: Archiving operations (cont. 2)."
relates_to:
  - by-subject/python/3/python-3-library-shutil.md
  - by-subject/python/3/python-3-library-shutil-8.md
  - by-subject/python/3/python-3-library-shutil-10.md
---

# shutil — High-level file operations

> Source: https://docs.python.org/3/library/shutil.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use shutil — High-level file operations: Archiving operations (cont. 2).

## Archiving operations (cont. 2)

Register an archiver for the format name.

function is the callable that will be used to create archives. The callable will receive the base_name of the file to create, followed by the base_dir (which defaults to [os.curdir](by-subject/python/3/python-3-library-os.md)) to start archiving from. Further arguments are passed as keyword arguments: owner, group, dry_run and logger (as passed in make_archive()).

If function has the custom attribute function.supports_root_dir set to True, the root_dir argument is passed as a keyword argument. Otherwise the current working directory of the process is temporarily changed to root_dir before calling function. In this case make_archive() is not thread-safe.

If given, extra_args is a sequence of (name, value) pairs that will be used as extra keywords arguments when the archiver callable is used.

description is used by get_archive_formats() which returns the list of archivers. Defaults to an empty string.

Changed in version 3.12: Added support for functions supporting the root_dir argument.     shutil.unregister_archive_format(name)

Remove the archive format name from the list of supported formats.    shutil.unpack_archive(filename[, extract_dir[, format[, filter] ] ])

Unpack an archive. filename is the full path of the archive.

extract_dir is the name of the target directory where the archive is unpacked. If not provided, the current working directory is used.

format is the archive format: one of “zip”, “tar”, “gztar”, “bztar”, “xztar”, or “zstdtar”. Or any other format registered with register_unpack_format(). If not provided, unpack_archive() will use the archive file name extension and see if an unpacker was registered for that extension. In case none is found, a [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) is raised.

## Archiving operations (cont. 3)

The keyword-only filter argument is passed to the underlying unpacking function. For zip files, filter is not accepted. For tar files, it is recommended to use 'data' (default since Python 3.14), unless using features specific to tar and UNIX-like filesystems. (See [Extraction filters](https://docs.python.org/3/library/tarfile.html#tarfile-extraction-filter) for details.)

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) shutil.unpack_archive with arguments filename, extract_dir, format.

Warning

Never extract archives from untrusted sources without prior inspection. It is possible that files are created outside of the path specified in the extract_dir argument, for example, members that have absolute filenames or filenames with “..” components.

Since Python 3.14, the defaults for both built-in formats (zip and tar files) will prevent the most dangerous of such security issues, but will not prevent all unintended behavior. Read the [Hints for further verification](https://docs.python.org/3/library/tarfile.html#tarfile-further-verification) section for tar-specific details.

Changed in version 3.7: Accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object) for filename and extract_dir.

Changed in version 3.12: Added the filter argument.     shutil.register_unpack_format(name, extensions, function[, extra_args[, description] ])

Registers an unpack format. name is the name of the format and extensions is a list of extensions corresponding to the format, like .zip for Zip files.

function is the callable that will be used to unpack archives. The callable will receive:
- the path of the archive, as a positional argument;
- the directory the archive must be extracted to, as a positional argument;
- possibly a filter keyword argument, if it was given to unpack_archive();
- additional keyword arguments, specified by extra_args as a sequence of (name, value) tuples.
