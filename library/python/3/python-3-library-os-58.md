---
title: "os — Miscellaneous operating system interfaces: Process Management (cont. 23)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Process Management (cont. 23)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-57.md
  - by-subject/python/3/python-3-library-os-59.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Process Management (cont. 23).

## Process Management (cont. 23)

Return True if the process was stopped by delivery of a signal, otherwise return False.

WIFSTOPPED() only returns True if the waitpid() call was done using WUNTRACED option or when the process is being traced (see [ptrace(2)](https://manpages.debian.org/ptrace(2))).

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI, not Android, not iOS.     os.WIFSIGNALED(status)

Return True if the process was terminated by a signal, otherwise return False.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI, not Android, not iOS.     os.WIFEXITED(status)

Return True if the process exited terminated normally, that is, by calling exit() or _exit(), or by returning from main(); otherwise return False.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI, not Android, not iOS.     os.WEXITSTATUS(status)

Return the process exit status.

This function should be employed only if WIFEXITED() is true.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI, not Android, not iOS.     os.WSTOPSIG(status)

Return the signal which caused the process to stop.

This function should be employed only if WIFSTOPPED() is true.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI, not Android, not iOS.     os.WTERMSIG(status)

Return the number of the signal that caused the process to terminate.

This function should be employed only if WIFSIGNALED() is true.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix, not WASI, not Android, not iOS.

## Interface to the scheduler

These functions control how a process is allocated CPU time by the operating system. They are only available on some Unix platforms. For more detailed information, consult your Unix manpages.

Added in version 3.3.

The following scheduling policies are exposed if they are supported by the operating system.   os.SCHED_OTHER

The default scheduling policy.    os.SCHED_BATCH

Scheduling policy for CPU-intensive processes that tries to preserve interactivity on the rest of the computer.    os.SCHED_DEADLINE

Scheduling policy for tasks with deadline constraints.

Added in version 3.14.     os.SCHED_IDLE

Scheduling policy for extremely low priority background tasks.    os.SCHED_NORMAL

Alias for SCHED_OTHER.

Added in version 3.14.     os.SCHED_SPORADIC

Scheduling policy for sporadic server programs.    os.SCHED_FIFO

A First In First Out scheduling policy.    os.SCHED_RR

A round-robin scheduling policy.    os.SCHED_RESET_ON_FORK

This flag can be OR’ed with any other scheduling policy. When a process with this flag set forks, its child’s scheduling policy and priority are reset to the default.    class os.sched_param(sched_priority)

This class represents tunable scheduling parameters used in sched_setparam(), sched_setscheduler(), and sched_getparam(). It is immutable.

At the moment, there is only one possible parameter:   sched_priority

The scheduling priority for a scheduling policy.     os.sched_get_priority_min(policy)

Get the minimum priority value for policy. policy is one of the scheduling policy constants above.    os.sched_get_priority_max(policy)

Get the maximum priority value for policy. policy is one of the scheduling policy constants above.    os.sched_setscheduler(pid, policy, param, /)
