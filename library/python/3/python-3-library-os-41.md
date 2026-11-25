---
title: "os — Miscellaneous operating system interfaces: Files and Directories (cont. 43)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 43)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-40.md
  - by-subject/python/3/python-3-library-os-42.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 43).

## Files and Directories (cont. 43)

This function always supports paths relative to directory descriptors and not following symlinks. Note however that, unlike other functions, the fwalk() default value for follow_symlinks is False.

Note

Since fwalk() yields file descriptors, those are only valid until the next iteration step, so you should duplicate them (e.g. with dup()) if you want to keep them longer.

This example displays the number of bytes taken by non-directory files in each directory under the starting directory, except that it doesn’t look under any __pycache__ subdirectory:

```
import os
for root, dirs, files, rootfd in os.fwalk('python/Lib/xml'):
    print(root, "consumes", end=" ")
    print(sum([os.stat(name, dir_fd=rootfd).st_size for name in files]),
          end=" ")
    print("bytes in", len(files), "non-directory files")
    if '__pycache__' in dirs:
        dirs.remove('__pycache__')  # don't visit __pycache__ directories

```

In the next example, walking the tree bottom-up is essential: rmdir() doesn’t allow deleting a directory before the directory is empty:

```
# Delete everything reachable from the directory named in "top",
# assuming there are no symbolic links.
# CAUTION:  This is dangerous!  For example, if top == '/', it
# could delete all your disk files.
import os
for root, dirs, files, rootfd in os.fwalk(top, topdown=False):
    for name in files:
        os.unlink(name, dir_fd=rootfd)
    for name in dirs:
        os.rmdir(name, dir_fd=rootfd)

```

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.fwalk with arguments top, topdown, onerror, follow_symlinks, dir_fd.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix.

Added in version 3.3.

Changed in version 3.6: Accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object).

Changed in version 3.7: Added support for [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes) paths.     os.memfd_create(name[, flags=os.MFD_CLOEXEC])

## Files and Directories (cont. 44)

Create an anonymous file and return a file descriptor that refers to it. flags must be one of the os.MFD_* constants available on the system (or a bitwise ORed combination of them). By default, the new file descriptor is non-inheritable.

The name supplied in name is used as a filename and will be displayed as the target of the corresponding symbolic link in the directory /proc/self/fd/. The displayed name is always prefixed with memfd: and serves only for debugging purposes. Names do not affect the behavior of the file descriptor, and as such multiple files can have the same name without any side effects.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 3.17 with glibc >= 2.27.

Added in version 3.8.     os.MFD_CLOEXEC  os.MFD_ALLOW_SEALING  os.MFD_HUGETLB  os.MFD_HUGE_SHIFT  os.MFD_HUGE_MASK  os.MFD_HUGE_64KB  os.MFD_HUGE_512KB  os.MFD_HUGE_1MB  os.MFD_HUGE_2MB  os.MFD_HUGE_8MB  os.MFD_HUGE_16MB  os.MFD_HUGE_32MB  os.MFD_HUGE_256MB  os.MFD_HUGE_512MB  os.MFD_HUGE_1GB  os.MFD_HUGE_2GB  os.MFD_HUGE_16GB

These flags can be passed to memfd_create().

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 3.17 with glibc >= 2.27

The MFD_HUGE* flags are only available since Linux 4.14.

Added in version 3.8.     os.eventfd(initval[, flags=os.EFD_CLOEXEC])

Create and return an event file descriptor. The file descriptors supports raw read() and write() with a buffer size of 8, [select()](https://docs.python.org/3/library/select.html#select.select), [poll()](https://docs.python.org/3/library/select.html#select.poll) and similar. See man page [eventfd(2)](https://manpages.debian.org/eventfd(2)) for more information. By default, the new file descriptor is non-inheritable.

initval is the initial value of the event counter. The initial value must be a 32 bit unsigned integer. Please note that the initial value is limited to a 32 bit unsigned int although the event counter is an unsigned 64 bit integer with a maximum value of 264-2.
