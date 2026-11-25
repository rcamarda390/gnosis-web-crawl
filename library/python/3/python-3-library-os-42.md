---
title: "os — Miscellaneous operating system interfaces: Files and Directories (cont. 45)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 45)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-41.md
  - by-subject/python/3/python-3-library-os-43.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Files and Directories (cont. 45).

## Files and Directories (cont. 45)

flags can be constructed from EFD_CLOEXEC, EFD_NONBLOCK, and EFD_SEMAPHORE.

If EFD_SEMAPHORE is specified and the event counter is non-zero, eventfd_read() returns 1 and decrements the counter by one.

If EFD_SEMAPHORE is not specified and the event counter is non-zero, eventfd_read() returns the current event counter value and resets the counter to zero.

If the event counter is zero and EFD_NONBLOCK is not specified, eventfd_read() blocks.

eventfd_write() increments the event counter. Write blocks if the write operation would increment the counter to a value larger than 264-2.

Example:

```
import os

# semaphore with start value '1'
fd = os.eventfd(1, os.EFD_SEMAPHORE | os.EFD_CLOEXEC)
try:
    # acquire semaphore
    v = os.eventfd_read(fd)
    try:
        do_work()
    finally:
        # release semaphore
        os.eventfd_write(fd, v)
finally:
    os.close(fd)

```

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 2.6.27 with glibc >= 2.8

Added in version 3.10.     os.eventfd_read(fd)

Read value from an eventfd() file descriptor and return a 64 bit unsigned int. The function does not verify that fd is an eventfd().

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 2.6.27

Added in version 3.10.     os.eventfd_write(fd, value)

Add value to an eventfd() file descriptor. value must be a 64 bit unsigned int. The function does not verify that fd is an eventfd().

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 2.6.27

Added in version 3.10.     os.EFD_CLOEXEC

Set close-on-exec flag for new eventfd() file descriptor.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 2.6.27

Added in version 3.10.     os.EFD_NONBLOCK

## Files and Directories (cont. 46)

Set O_NONBLOCK status flag for new eventfd() file descriptor.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 2.6.27

Added in version 3.10.     os.EFD_SEMAPHORE

Provide semaphore-like semantics for reads from an eventfd() file descriptor. On read the internal counter is decremented by one.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 2.6.30

Added in version 3.10.
