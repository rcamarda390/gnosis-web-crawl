---
title: "os — Miscellaneous operating system interfaces: Timer File Descriptors (cont. 2)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Timer File Descriptors (cont. 2)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-43.md
  - by-subject/python/3/python-3-library-os-45.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Timer File Descriptors (cont. 2).

## Timer File Descriptors (cont. 2)

However, if the TFD_TIMER_ABSTIME flag is set, the timer will fire when the timer’s clock (set by clockid in timerfd_create()) reaches initial seconds.

The timer’s interval is set by the interval real number. If interval is zero, the timer only fires once, on the initial expiration. If interval is greater than zero, the timer fires every time interval seconds have elapsed since the previous expiration. If interval is less than zero, it raises [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) with errno set to [errno.EINVAL](https://docs.python.org/3/library/errno.html#errno.EINVAL).

If the TFD_TIMER_CANCEL_ON_SET flag is set along with TFD_TIMER_ABSTIME and the clock for this timer is [time.CLOCK_REALTIME](https://docs.python.org/3/library/time.html#time.CLOCK_REALTIME), the timer is marked as cancelable if the real-time clock is changed discontinuously. Reading the descriptor is aborted with the error [errno.ECANCELED](https://docs.python.org/3/library/errno.html#errno.ECANCELED).

Linux manages system clock as UTC. A daylight-savings time transition is done by changing time offset only and doesn’t cause discontinuous system clock change.

Discontinuous system clock change will be caused by the following events:
- settimeofday
- clock_settime
- set the system date and time by date command

Return a two-item tuple of (next_expiration, interval) from the previous timer state, before this function executed.

See also

[timerfd_create(2)](https://manpages.debian.org/timerfd_create(2)), [timerfd_settime(2)](https://manpages.debian.org/timerfd_settime(2)), [settimeofday(2)](https://manpages.debian.org/settimeofday(2)), [clock_settime(2)](https://manpages.debian.org/clock_settime(2)), and [date(1)](https://manpages.debian.org/date(1)).

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 2.6.27 with glibc >= 2.8

Added in version 3.13.     os.timerfd_settime_ns(fd, /, *, flags=0, initial=0, interval=0)

## Timer File Descriptors (cont. 3)

Similar to timerfd_settime(), but use time as nanoseconds. This function operates the same interval timer as timerfd_settime().

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 2.6.27 with glibc >= 2.8

Added in version 3.13.     os.timerfd_gettime(fd, /)

Return a two-item tuple of floats (next_expiration, interval).

next_expiration denotes the relative time until the timer next fires, regardless of if the TFD_TIMER_ABSTIME flag is set.

interval denotes the timer’s interval. If zero, the timer will only fire once, after next_expiration seconds have elapsed.

See also

[timerfd_gettime(2)](https://manpages.debian.org/timerfd_gettime(2))

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 2.6.27 with glibc >= 2.8

Added in version 3.13.     os.timerfd_gettime_ns(fd, /)

Similar to timerfd_gettime(), but return time as nanoseconds.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 2.6.27 with glibc >= 2.8

Added in version 3.13.     os.TFD_NONBLOCK

A flag for the timerfd_create() function, which sets the O_NONBLOCK status flag for the new timer file descriptor. If TFD_NONBLOCK is not set as a flag, read() blocks.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 2.6.27 with glibc >= 2.8

Added in version 3.13.     os.TFD_CLOEXEC

A flag for the timerfd_create() function, If TFD_CLOEXEC is set as a flag, set close-on-exec flag for new file descriptor.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 2.6.27 with glibc >= 2.8

Added in version 3.13.     os.TFD_TIMER_ABSTIME

A flag for the timerfd_settime() and timerfd_settime_ns() functions. If this flag is set, initial is interpreted as an absolute value on the timer’s clock (in UTC seconds or nanoseconds since the Unix Epoch).
