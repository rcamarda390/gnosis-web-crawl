---
title: "os — Miscellaneous operating system interfaces: Timer File Descriptors"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Timer File Descriptors."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-42.md
  - by-subject/python/3/python-3-library-os-44.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Timer File Descriptors.

## Timer File Descriptors

Added in version 3.13.

These functions provide support for Linux’s timer file descriptor API. Naturally, they are all only available on Linux.   os.timerfd_create(clockid, /, *, flags=0)

Create and return a timer file descriptor (timerfd).

The file descriptor returned by timerfd_create() supports:
- read()
- [select()](https://docs.python.org/3/library/select.html#select.select)
- [poll()](https://docs.python.org/3/library/select.html#select.poll)

The file descriptor’s read() method can be called with a buffer size of 8. If the timer has already expired one or more times, read() returns the number of expirations with the host’s endianness, which may be converted to an [int](https://docs.python.org/3/builtins/functions.html#int) by int.from_bytes(x, byteorder=sys.byteorder).

[select()](https://docs.python.org/3/library/select.html#select.select) and [poll()](https://docs.python.org/3/library/select.html#select.poll) can be used to wait until timer expires and the file descriptor is readable.

clockid must be a valid [clock ID](https://docs.python.org/3/library/time.html#time-clock-id-constants), as defined in the [time](https://docs.python.org/3/library/time.html#module-time) module:
- [time.CLOCK_REALTIME](https://docs.python.org/3/library/time.html#time.CLOCK_REALTIME)
- [time.CLOCK_MONOTONIC](https://docs.python.org/3/library/time.html#time.CLOCK_MONOTONIC)
- [time.CLOCK_BOOTTIME](https://docs.python.org/3/library/time.html#time.CLOCK_BOOTTIME) (Since Linux 3.15 for timerfd_create)

If clockid is [time.CLOCK_REALTIME](https://docs.python.org/3/library/time.html#time.CLOCK_REALTIME), a settable system-wide real-time clock is used. If the system clock is changed, the timer setting needs to be updated. To cancel the timer when the system clock is changed, see TFD_TIMER_CANCEL_ON_SET.

If clockid is [time.CLOCK_MONOTONIC](https://docs.python.org/3/library/time.html#time.CLOCK_MONOTONIC), a non-settable monotonically increasing clock is used. Even if the system clock is changed, the timer setting will not be affected.

If clockid is [time.CLOCK_BOOTTIME](https://docs.python.org/3/library/time.html#time.CLOCK_BOOTTIME), it is the same as [time.CLOCK_MONOTONIC](https://docs.python.org/3/library/time.html#time.CLOCK_MONOTONIC) except it includes any time that the system is suspended.

## Timer File Descriptors (cont. 1)

The file descriptor’s behaviour can be modified by specifying a flags value. Any of the following variables may be used, combined using bitwise OR (the | operator):
- TFD_NONBLOCK
- TFD_CLOEXEC

If TFD_NONBLOCK is not set as a flag, read() blocks until the timer expires. If it is set as a flag, read() doesn’t block, but if there hasn’t been an expiration since the last call to read, read() raises [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) with errno set to [errno.EAGAIN](https://docs.python.org/3/library/errno.html#errno.EAGAIN).

TFD_CLOEXEC is always set by Python automatically.

The file descriptor must be closed with os.close() when it is no longer needed, or else the file descriptor will be leaked.

See also

The [timerfd_create(2)](https://manpages.debian.org/timerfd_create(2)) man page.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 2.6.27 with glibc >= 2.8

Added in version 3.13.     os.timerfd_settime(fd, /, *, flags=0, initial=0.0, interval=0.0)

Alter a timer file descriptor’s internal timer. This function operates the same interval timer as timerfd_settime_ns().

fd must be a valid timer file descriptor.

The timer’s behaviour can be modified by specifying a flags value. Any of the following variables may be used, combined using bitwise OR (the | operator):
- TFD_TIMER_ABSTIME
- TFD_TIMER_CANCEL_ON_SET

The timer is disabled by setting initial to zero (0). If initial is greater than zero, the timer is enabled. If initial is less than zero, it raises an [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) exception with errno set to [errno.EINVAL](https://docs.python.org/3/library/errno.html#errno.EINVAL).

By default the timer will fire when initial seconds have elapsed.
