---
title: "os — Miscellaneous operating system interfaces: Process Parameters (cont. 11)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Process Parameters (cont. 11)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-8.md
  - by-subject/python/3/python-3-library-os-10.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Process Parameters (cont. 11).

## Process Parameters (cont. 11)

Name of machine on network. Some systems truncate nodename to 8 characters or to the leading component; a better way to get the hostname is [socket.gethostname()](https://docs.python.org/3/library/socket.html#socket.gethostname) or even socket.gethostbyaddr(socket.gethostname()).    release

Operating system release.    version

Operating system version.    machine

Hardware identifier.     os.unsetenv(key, /)

Unset (delete) the environment variable named key. Such changes to the environment affect subprocesses started with os.system(), popen() or fork() and execv().

Deletion of items in os.environ is automatically translated into a corresponding call to unsetenv(); however, calls to unsetenv() don’t update os.environ, so it is actually preferable to delete items of os.environ.

See also the os.reload_environ() function.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) os.unsetenv with argument key.

Changed in version 3.9: The function is now always available and is also available on Windows.     os.unshare(flags)

Disassociate parts of the process execution context, and move them into a newly created namespace. See the [unshare(2)](https://manpages.debian.org/unshare(2)) man page for more details. The flags argument is a bit mask, combining zero or more of the CLONE_* constants, that specifies which parts of the execution context should be unshared from their existing associations and moved to a new namespace. If the flags argument is 0, no changes are made to the calling process’s execution context.

[Availability](https://docs.python.org/3/library/intro.html#availability): Linux >= 2.6.16.

Added in version 3.12.

See also

The setns() function.

## Process Parameters (cont. 12)

Flags to the unshare() function, if the implementation supports them. See [unshare(2)](https://manpages.debian.org/unshare(2)) in the Linux manual for their exact effect and availability.   os.CLONE_FILES  os.CLONE_FS  os.CLONE_NEWCGROUP  os.CLONE_NEWIPC  os.CLONE_NEWNET  os.CLONE_NEWNS  os.CLONE_NEWPID  os.CLONE_NEWTIME  os.CLONE_NEWUSER  os.CLONE_NEWUTS  os.CLONE_SIGHAND  os.CLONE_SYSVSEM  os.CLONE_THREAD  os.CLONE_VM

## File Object Creation

These functions create new [file objects](https://docs.python.org/3/glossary.html#term-file-object). (See also open() for opening file descriptors.)   os.fdopen(fd, *args, **kwargs)

Return an open file object connected to the file descriptor fd. This is an alias of the [open()](https://docs.python.org/3/builtins/functions.html#open) built-in function and accepts the same arguments. The only difference is that the first argument of fdopen() must always be an integer.
