---
title: "os — Miscellaneous operating system interfaces: Process Parameters (cont. 3)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Process Parameters (cont. 3)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-4.md
  - by-subject/python/3/python-3-library-os-6.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Process Parameters (cont. 3).

## Process Parameters (cont. 3)

Added in version 3.6.    abstractmethod __fspath__()

Return the file system path representation of the object.

The method should only return a [str](https://docs.python.org/3/builtins/stdtypes.html#str) or [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes) object, with the preference being for str.     os.getenv(key, default=None)

Return the value of the environment variable key as a string if it exists, or default if it doesn’t. key is a string. Note that since getenv() uses os.environ, the mapping of getenv() is similarly also captured on import, and the function may not reflect future environment changes.

On Unix, keys and values are decoded with [sys.getfilesystemencoding()](by-subject/python/3/python-3-library-sys.md) and 'surrogateescape' error handler. Use os.getenvb() if you would like to use a different encoding.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, Windows.     os.getenvb(key, default=None)

Return the value of the environment variable key as bytes if it exists, or default if it doesn’t. key must be bytes. Note that since getenvb() uses os.environb, the mapping of getenvb() is similarly also captured on import, and the function may not reflect future environment changes.

getenvb() is only available if supports_bytes_environ is True.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix.

Added in version 3.2.     os.get_exec_path(env=None)

Returns the list of directories that will be searched for a named executable, similar to a shell, when launching a process. env, when specified, should be an environment variable dictionary to lookup the PATH in. By default, when env is None, environ is used.

Added in version 3.2.     os.getegid()

Return the effective group id of the current process. This corresponds to the “set id” bit on the file being executed in the current process.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.     os.geteuid()

Return the current process’s effective user id.

## Process Parameters (cont. 4)

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.     os.getgid()

Return the real group id of the current process.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix.

The function is a stub on WASI, see [WebAssembly platforms](https://docs.python.org/3/library/intro.html#wasm-availability) for more information.     os.getgrouplist(user, group, /)

Return list of group ids that user belongs to. If group is not in the list, it is included; typically, group is specified as the group ID field from the password record for user, because that group ID will otherwise be potentially omitted.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.

Added in version 3.3.     os.getgroups()

Return list of supplemental group ids associated with the current process.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI.

Note

On macOS, getgroups() behavior differs somewhat from other Unix platforms. If the Python interpreter was built with a deployment target of 10.5 or earlier, getgroups() returns the list of effective group ids associated with the current user process; this list is limited to a system-defined number of entries, typically 16, and may be modified by calls to setgroups() if suitably privileged. If built with a deployment target greater than 10.5, getgroups() returns the current group access list for the user associated with the effective user id of the process; the group access list may change over the lifetime of the process, it is not affected by calls to setgroups(), and its length is not limited to 16. The deployment target value can be obtained with [sysconfig.get_config_var('MACOSX_DEPLOYMENT_TARGET')](https://docs.python.org/3/library/sysconfig.html#sysconfig.get_config_var).     os.getlogin()
