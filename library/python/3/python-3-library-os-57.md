---
title: "os — Miscellaneous operating system interfaces: Process Management (cont. 21)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Process Management (cont. 21)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-56.md
  - by-subject/python/3/python-3-library-os-58.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Process Management (cont. 21).

## Process Management (cont. 21)

This options flag for waitid() causes child processes that have been stopped by the delivery of a signal to be reported.

This option is not available for the other wait* functions.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI, not Android, not iOS.

Added in version 3.3.     os.WUNTRACED

This options flag for waitpid(), wait3(), and wait4() causes child processes to also be reported if they have been stopped but their current state has not been reported since they were stopped.

This option is not available for waitid().

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI, not Android, not iOS.     os.WNOHANG

This options flag causes waitpid(), wait3(), wait4(), and waitid() to return right away if no child process status is available immediately.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI, not Android, not iOS.     os.WNOWAIT

This options flag causes waitid() to leave the child in a waitable state, so that a later wait*() call can be used to retrieve the child status information again.

This option is not available for the other wait* functions.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI, not Android, not iOS.     os.CLD_EXITED  os.CLD_KILLED  os.CLD_DUMPED  os.CLD_TRAPPED  os.CLD_STOPPED  os.CLD_CONTINUED

These are the possible values for si_code in the result returned by waitid().

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI, not Android, not iOS.

Added in version 3.3.

Changed in version 3.9: Added CLD_KILLED and CLD_STOPPED values.     os.waitstatus_to_exitcode(status)

Convert a wait status to an exit code.

## Process Management (cont. 22)

On Unix:
- If the process exited normally (if WIFEXITED(status) is true), return the process exit status (return WEXITSTATUS(status)): result greater than or equal to 0.
- If the process was terminated by a signal (if WIFSIGNALED(status) is true), return -signum where signum is the number of the signal that caused the process to terminate (return -WTERMSIG(status)): result less than 0.
- Otherwise, raise a [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError).

On Windows, return status shifted right by 8 bits.

On Unix, if the process is being traced or if waitpid() was called with WUNTRACED option, the caller must first check if WIFSTOPPED(status) is true. This function must not be called if WIFSTOPPED(status) is true.

See also

WIFEXITED(), WEXITSTATUS(), WIFSIGNALED(), WTERMSIG(), WIFSTOPPED(), WSTOPSIG() functions.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, Windows, not WASI, not Android, not iOS.

Added in version 3.9.

The following functions take a process status code as returned by system(), wait(), or waitpid() as a parameter. They may be used to determine the disposition of a process.   os.WCOREDUMP(status, /)

Return True if a core dump was generated for the process, otherwise return False.

This function should be employed only if WIFSIGNALED() is true.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI, not Android, not iOS.     os.WIFCONTINUED(status)

Return True if a stopped child has been resumed by delivery of [SIGCONT](https://docs.python.org/3/library/signal.html#signal.SIGCONT) (if the process has been continued from a job control stop), otherwise return False.

See WCONTINUED option.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI, not Android, not iOS.     os.WIFSTOPPED(status)
