---
title: "os — Miscellaneous operating system interfaces: Process Parameters (cont. 9)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Process Parameters (cont. 9)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-7.md
  - by-subject/python/3/python-3-library-os-9.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Process Parameters (cont. 9).

## Process Parameters (cont. 9)

Set program scheduling priority. The value which is one of PRIO_PROCESS, PRIO_PGRP, or PRIO_USER, and who is interpreted relative to which (a process identifier for PRIO_PROCESS, process group identifier for PRIO_PGRP, and a user ID for PRIO_USER). A zero value for who denotes (respectively) the calling process, the process group of the calling process, or the real user ID of the calling process. priority is a value in the range -20 to 19. The default priority is 0; lower priorities cause more favorable scheduling.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.

Added in version 3.3.     os.setregid(rgid, egid, /)

Set the current process’s real and effective group ids.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI, not Android.     os.setresgid(rgid, egid, sgid, /)

Set the current process’s real, effective, and saved group ids.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI, not Android, not macOS, not iOS.

Added in version 3.2.     os.setresuid(ruid, euid, suid, /)

Set the current process’s real, effective, and saved user ids.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI, not Android, not macOS, not iOS.

Added in version 3.2.     os.setreuid(ruid, euid, /)

Set the current process’s real and effective user ids.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI, not Android.     os.getsid(pid, /)

Call the system call getsid(). See the Unix manual for the semantics.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.     os.setsid()

Call the system call setsid(). See the Unix manual for the semantics.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.     os.setuid(uid, /)

Set the current process’s user id.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI, not Android.     os.strerror(code, /)

## Process Parameters (cont. 10)

Return the error message corresponding to the error code in code. On platforms where strerror() returns NULL when given an unknown error number, [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) is raised.    os.supports_bytes_environ

True if the native OS type of the environment is bytes (eg. False on Windows).

Added in version 3.2.     os.umask(mask, /)

Set the current numeric umask and return the previous umask.

The function is a stub on WASI, see [WebAssembly platforms](https://docs.python.org/3/library/intro.html#wasm-availability) for more information.    os.uname()

Returns information identifying the current operating system. The return value is a uname_result.

On macOS, iOS and Android, this returns the kernel name and release (i.e., 'Darwin' on macOS and iOS; 'Linux' on Android). [platform.uname()](https://docs.python.org/3/library/platform.html#platform.uname) can be used to get the user-facing operating system name and release on iOS and Android.

See also

[sys.platform](by-subject/python/3/python-3-library-sys.md) which has finer granularity.

The [platform](https://docs.python.org/3/library/platform.html#module-platform) module provides detailed checks for the system’s identity.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix.

Changed in version 3.3: Return type changed from a tuple to a tuple-like object with named attributes.     class os.uname_result

Name and information about the system returned by os.uname(). These attributes correspond to the members described in [uname(2)](https://manpages.debian.org/uname(2)).

For backwards compatibility, this object is also iterable, behaving like a five-tuple containing sysname, nodename, release, version, and machine in that order.   sysname

Operating system name.    nodename
