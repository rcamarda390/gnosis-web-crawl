---
title: "os — Miscellaneous operating system interfaces: Process Parameters (cont. 7)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Process Parameters (cont. 7)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-6.md
  - by-subject/python/3/python-3-library-os-8.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Process Parameters (cont. 7).

## Process Parameters (cont. 7)

See also the os.reload_environ() function.

Note

On some platforms, including FreeBSD and macOS, setting environ may cause memory leaks. Refer to the system documentation for putenv().

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.putenv with arguments key, value.

Changed in version 3.9: The function is now always available.     os.setegid(egid, /)

Set the current process’s effective group id.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI, not Android.     os.seteuid(euid, /)

Set the current process’s effective user id.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI, not Android.     os.setgid(gid, /)

Set the current process’ group id.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI, not Android.     os.setgroups(groups, /)

Set the list of supplemental group ids associated with the current process to groups. groups must be a sequence, and each element must be an integer identifying a group. This operation is typically available only to the superuser.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.

Note

On macOS, the length of groups may not exceed the system-defined maximum number of effective group ids, typically 16. See the documentation for getgroups() for cases where it may not return the same group list set by calling setgroups().     os.setns(fd, nstype=0)

Reassociate the current thread with a Linux namespace. See the [setns(2)](https://manpages.debian.org/setns(2)) and [namespaces(7)](https://manpages.debian.org/namespaces(7)) man pages for more details.

If fd refers to a /proc/pid/ns/ link, setns() reassociates the calling thread with the namespace associated with that link, and nstype may be set to one of the CLONE_NEW* constants to impose constraints on the operation (0 means no constraints).

## Process Parameters (cont. 8)

Since Linux 5.8, fd may refer to a PID file descriptor obtained from pidfd_open(). In this case, setns() reassociates the calling thread into one or more of the same namespaces as the thread referred to by fd. This is subject to any constraints imposed by nstype, which is a bit mask combining one or more of the CLONE_NEW* constants, e.g. setns(fd, os.CLONE_NEWUTS | os.CLONE_NEWPID). The caller’s memberships in unspecified namespaces are left unchanged.

fd can be any object with a [fileno()](by-subject/python/3/python-3-library-io.md) method, or a raw file descriptor.

This example reassociates the thread with the init process’s network namespace:

```
fd = os.open("/proc/1/ns/net", os.O_RDONLY)
os.setns(fd, os.CLONE_NEWNET)
os.close(fd)

```

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 3.0 with glibc >= 2.14.

Added in version 3.12.

See also

The unshare() function.     os.setpgrp()

Call the system call setpgrp() or setpgrp(0, 0) depending on which version is implemented (if any). See the Unix manual for the semantics.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.     os.setpgid(pid, pgrp, /)

Call the system call setpgid() to set the process group id of the process with id pid to the process group with id pgrp. See the Unix manual for the semantics.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.     os.setpriority(which, who, priority)
