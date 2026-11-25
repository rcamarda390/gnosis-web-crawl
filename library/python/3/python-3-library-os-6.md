---
title: "os — Miscellaneous operating system interfaces: Process Parameters (cont. 5)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Process Parameters (cont. 5)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-5.md
  - by-subject/python/3/python-3-library-os-7.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Process Parameters (cont. 5).

## Process Parameters (cont. 5)

Return the name of the user logged in on the controlling terminal of the process. For most purposes, it is more useful to use [getpass.getuser()](https://docs.python.org/3/library/getpass.html#getpass.getuser) since the latter checks the environment variables LOGNAME or USERNAME to find out who the user is, and falls back to pwd.getpwuid(os.getuid())[0] to get the login name of the current real user id.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, Windows, not WASI.     os.getpgid(pid)

Return the process group id of the process with process id pid. If pid is 0, the process group id of the current process is returned.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.     os.getpgrp()

Return the id of the current process group.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.     os.getpid()

Return the current process id.

The function is a stub on WASI, see [WebAssembly platforms](https://docs.python.org/3/library/intro.html#wasm-availability) for more information.    os.getppid()

Return the parent’s process id. When the parent process has exited, on Unix the id returned is the one of the init process (1), on Windows it is still the same id, which may be already reused by another process.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, Windows, not WASI.

Changed in version 3.2: Added support for Windows.     os.getpriority(which, who)

Get program scheduling priority. The value which is one of PRIO_PROCESS, PRIO_PGRP, or PRIO_USER, and who is interpreted relative to which (a process identifier for PRIO_PROCESS, process group identifier for PRIO_PGRP, and a user ID for PRIO_USER). A zero value for who denotes (respectively) the calling process, the process group of the calling process, or the real user ID of the calling process.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.

Added in version 3.3.     os.PRIO_PROCESS  os.PRIO_PGRP  os.PRIO_USER

Parameters for the getpriority() and setpriority() functions.

## Process Parameters (cont. 6)

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.

Added in version 3.3.     os.PRIO_DARWIN_THREAD  os.PRIO_DARWIN_PROCESS  os.PRIO_DARWIN_BG  os.PRIO_DARWIN_NONUI

Parameters for the getpriority() and setpriority() functions.

[Availability](https://docs.python.org/3/library/intro.html#availability): macOS

Added in version 3.12.     os.getresuid()

Return a tuple (ruid, euid, suid) denoting the current process’s real, effective, and saved user ids.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI, not macOS, not iOS.

Added in version 3.2.     os.getresgid()

Return a tuple (rgid, egid, sgid) denoting the current process’s real, effective, and saved group ids.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI, not macOS, not iOS.

Added in version 3.2.     os.getuid()

Return the current process’s real user id.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix.

The function is a stub on WASI, see [WebAssembly platforms](https://docs.python.org/3/library/intro.html#wasm-availability) for more information.     os.initgroups(username, gid, /)

Call the system initgroups() to initialize the group access list with all of the groups of which the specified username is a member, plus the specified group id.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI, not Android.

Added in version 3.2.     os.putenv(key, value, /)

Set the environment variable named key to the string value. Such changes to the environment affect subprocesses started with os.system(), popen() or fork() and execv().

Assignments to items in os.environ are automatically translated into corresponding calls to putenv(); however, calls to putenv() don’t update os.environ, so it is actually preferable to assign to items of os.environ. This also applies to getenv() and getenvb(), which respectively use os.environ and os.environb in their implementations.
