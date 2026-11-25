---
title: "subprocess — Subprocess management: Popen Constructor (cont. 6)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/subprocess.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use subprocess — Subprocess management: Popen Constructor (cont. 6)."
relates_to:
  - by-subject/python/3/python-3-library-subprocess.md
  - by-subject/python/3/python-3-library-subprocess-7.md
  - by-subject/python/3/python-3-library-subprocess-9.md
---

# subprocess — Subprocess management

> Source: https://docs.python.org/3/library/subprocess.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use subprocess — Subprocess management: Popen Constructor (cont. 6).

## Popen Constructor (cont. 6)

[Availability](https://docs.python.org/3/library/intro.html#availability): POSIX

Changed in version 3.2: start_new_session was added.

If process_group is a non-negative integer, the setpgid(0, value) system call will be made in the child process prior to the execution of the subprocess.

[Availability](https://docs.python.org/3/library/intro.html#availability): POSIX

Changed in version 3.11: process_group was added.

If group is not None, the setregid() system call will be made in the child process prior to the execution of the subprocess. If the provided value is a string, it will be looked up via [grp.getgrnam()](https://docs.python.org/3/library/grp.html#grp.getgrnam) and the value in gr_gid will be used. If the value is an integer, it will be passed verbatim. (POSIX only)

[Availability](https://docs.python.org/3/library/intro.html#availability): POSIX

Added in version 3.9.

If extra_groups is not None, the setgroups() system call will be made in the child process prior to the execution of the subprocess. Strings provided in extra_groups will be looked up via [grp.getgrnam()](https://docs.python.org/3/library/grp.html#grp.getgrnam) and the values in gr_gid will be used. Integer values will be passed verbatim. (POSIX only)

[Availability](https://docs.python.org/3/library/intro.html#availability): POSIX

Added in version 3.9.

If user is not None, the setreuid() system call will be made in the child process prior to the execution of the subprocess. If the provided value is a string, it will be looked up via [pwd.getpwnam()](https://docs.python.org/3/library/pwd.html#pwd.getpwnam) and the value in pw_uid will be used. If the value is an integer, it will be passed verbatim. (POSIX only)

Note

Specifying user will not drop existing supplementary group memberships! The caller must also pass extra_groups=() to reduce the group membership of the child process for security purposes.

[Availability](https://docs.python.org/3/library/intro.html#availability): POSIX

Added in version 3.9.

If umask is not negative, the umask() system call will be made in the child process prior to the execution of the subprocess.

[Availability](https://docs.python.org/3/library/intro.html#availability): POSIX

Added in version 3.9.

## Popen Constructor (cont. 7)

If env is not None, it must be a mapping that defines the environment variables for the new process; these are used instead of the default behavior of inheriting the current process’ environment. This mapping can be str to str on any platform or bytes to bytes on POSIX platforms much like [os.environ](by-subject/python/3/python-3-library-os.md) or [os.environb](by-subject/python/3/python-3-library-os.md).

Note

If specified, env must provide any variables required for the program to execute. On Windows, in order to run a [side-by-side assembly](https://en.wikipedia.org/wiki/Side-by-Side_Assembly) the specified env must include a valid %SystemRoot%.

If encoding or errors are specified, or text is true, the file objects stdin, stdout and stderr are opened in text mode with the specified encoding and errors, as described above in Frequently Used Arguments. The universal_newlines argument is equivalent to text and is provided for backwards compatibility. By default, file objects are opened in binary mode.

Added in version 3.6: encoding and errors were added.

Added in version 3.7: text was added as a more readable alias for universal_newlines.

If given, startupinfo will be a STARTUPINFO object, which is passed to the underlying CreateProcess function.
