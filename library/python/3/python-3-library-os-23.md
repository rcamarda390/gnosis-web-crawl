---
title: "os — Miscellaneous operating system interfaces: Files and Directories (cont. 7)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 7)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-22.md
  - by-subject/python/3/python-3-library-os-24.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 7).

## Files and Directories (cont. 7)

Changed in version 3.6: Accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object).     os.link(src, dst, *, src_dir_fd=None, dst_dir_fd=None, follow_symlinks=True)

Create a hard link pointing to src named dst.

This function can support specifying src_dir_fd and/or dst_dir_fd to supply paths relative to directory descriptors, and not following symlinks. The default value of follow_symlinks is False on Windows.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.link with arguments src, dst, src_dir_fd, dst_dir_fd.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, Windows.

Changed in version 3.2: Added Windows support.

Changed in version 3.3: Added the src_dir_fd, dst_dir_fd, and follow_symlinks parameters.

Changed in version 3.6: Accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object) for src and dst.     os.listdir(path='.')

Return a list containing the names of the entries in the directory given by path. The list is in arbitrary order, and does not include the special entries '.' and '..' even if they are present in the directory. If a file is removed from or added to the directory during the call of this function, whether a name for that file be included is unspecified.

path may be a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object). If path is of type bytes (directly or indirectly through the PathLike interface), the filenames returned will also be of type bytes; in all other circumstances, they will be of type str.

This function can also support specifying a file descriptor; the file descriptor must refer to a directory.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.listdir with argument path.

Note

To encode str filenames to bytes, use fsencode().

See also

The scandir() function returns directory entries along with file attribute information, giving better performance for many common use cases.

## Files and Directories (cont. 8)

Changed in version 3.2: The path parameter became optional.

Changed in version 3.3: Added support for specifying path as an open file descriptor.

Changed in version 3.6: Accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object).

Changed in version 3.15: os.listdir(-1) now fails with OSError(errno.EBADF) rather than listing the current directory.     os.listdrives()

Return a list containing the names of drives on a Windows system.

A drive name typically looks like 'C:\\'. Not every drive name will be associated with a volume, and some may be inaccessible for a variety of reasons, including permissions, network connectivity or missing media. This function does not test for access.

May raise [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) if an error occurs collecting the drive names.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.listdrives with no arguments.

[Availability](https://docs.python.org/3/library/intro.html#availability): Windows

Added in version 3.12.     os.listmounts(volume)

Return a list containing the mount points for a volume on a Windows system.

volume must be represented as a GUID path, like those returned by os.listvolumes(). Volumes may be mounted in multiple locations or not at all. In the latter case, the list will be empty. Mount points that are not associated with a volume will not be returned by this function.

The mount points return by this function will be absolute paths, and may be longer than the drive name.

Raises [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) if the volume is not recognized or if an error occurs collecting the paths.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.listmounts with argument volume.

[Availability](https://docs.python.org/3/library/intro.html#availability): Windows

Added in version 3.12.     os.listvolumes()

Return a list containing the volumes in the system.
