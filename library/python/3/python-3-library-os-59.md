---
title: "os — Miscellaneous operating system interfaces: Interface to the scheduler (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Interface to the scheduler (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-58.md
  - by-subject/python/3/python-3-library-os-60.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Interface to the scheduler (cont. 1).

## Interface to the scheduler (cont. 1)

Set the scheduling policy for the process with PID pid. A pid of 0 means the calling process. policy is one of the scheduling policy constants above. param is a sched_param instance.    os.sched_getscheduler(pid, /)

Return the scheduling policy for the process with PID pid. A pid of 0 means the calling process. The result is one of the scheduling policy constants above.    os.sched_setparam(pid, param, /)

Set the scheduling parameters for the process with PID pid. A pid of 0 means the calling process. param is a sched_param instance.    os.sched_getparam(pid, /)

Return the scheduling parameters as a sched_param instance for the process with PID pid. A pid of 0 means the calling process.    os.sched_rr_get_interval(pid, /)

Return the round-robin quantum in seconds for the process with PID pid. A pid of 0 means the calling process.    os.sched_yield()

Voluntarily relinquish the CPU. See [sched_yield(2)](https://manpages.debian.org/sched_yield(2)) for details.    os.sched_setaffinity(pid, mask, /)

Restrict the process with PID pid (or the current process if zero) to a set of CPUs. mask is an iterable of integers representing the set of CPUs to which the process should be restricted.    os.sched_getaffinity(pid, /)

Return the set of CPUs the process with PID pid is restricted to.

If pid is zero, return the set of CPUs the calling thread of the current process is restricted to.

See also the process_cpu_count() function.

## Miscellaneous System Information   os.confstr(name, /)

Return string-valued system configuration values. name specifies the configuration value to retrieve; it may be a string which is the name of a defined system value; these names are specified in a number of standards (POSIX, Unix 95, Unix 98, and others). Some platforms define additional names as well. The names known to the host operating system are given as the keys of the confstr_names dictionary. For configuration variables not included in that mapping, passing an integer for name is also accepted.

If the configuration value specified by name isn’t defined, None is returned.

If name is a string and is not known, [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) is raised. If a specific value for name is not supported by the host system, even if it is included in confstr_names, an [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) is raised with [errno.EINVAL](https://docs.python.org/3/library/errno.html#errno.EINVAL) for the error number.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix.     os.confstr_names

Dictionary mapping names accepted by confstr() to the integer values defined for those names by the host operating system. This can be used to determine the set of names known to the system.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix.     os.cpu_count()

Return the number of logical CPUs in the system. Returns None if undetermined.

The process_cpu_count() function can be used to get the number of logical CPUs usable by the calling thread of the current process.

Added in version 3.4.

Changed in version 3.13: If [-X cpu_count](by-subject/python/3/python-3-using-cmdline.md) is given or [PYTHON_CPU_COUNT](by-subject/python/3/python-3-using-cmdline.md) is set, cpu_count() returns the override value n.     os.getloadavg()

Return the number of processes in the system run queue averaged over the last 1, 5, and 15 minutes or raises [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) if the load average was unobtainable.
