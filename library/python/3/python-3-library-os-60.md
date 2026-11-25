---
title: "os — Miscellaneous operating system interfaces: Miscellaneous System Information   os.confstr(name, /) (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/os.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use os — Miscellaneous operating system interfaces: Miscellaneous System Information   os.confstr(name, /) (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-library-os.md
  - by-subject/python/3/python-3-library-os-59.md
  - by-subject/python/3/python-3-library-os-61.md
---

# os — Miscellaneous operating system interfaces

> Source: https://docs.python.org/3/library/os.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use os — Miscellaneous operating system interfaces: Miscellaneous System Information   os.confstr(name, /) (cont. 1).

## Miscellaneous System Information   os.confstr(name, /) (cont. 1)

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix.     os.process_cpu_count()

Get the number of logical CPUs usable by the calling thread of the current process. Returns None if undetermined. It can be less than cpu_count() depending on the CPU affinity.

The cpu_count() function can be used to get the number of logical CPUs in the system.

If [-X cpu_count](by-subject/python/3/python-3-using-cmdline.md) is given or [PYTHON_CPU_COUNT](by-subject/python/3/python-3-using-cmdline.md) is set, process_cpu_count() returns the override value n.

See also the sched_getaffinity() function.

Added in version 3.13.     os.sysconf(name, /)

Return integer-valued system configuration values. If the configuration value specified by name isn’t defined, -1 is returned. The comments regarding the name parameter for confstr() apply here as well; the dictionary that provides information on the known names is given by sysconf_names.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix.     os.sysconf_names

Dictionary mapping names accepted by sysconf() to the integer values defined for those names by the host operating system. This can be used to determine the set of names known to the system.

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix.

Changed in version 3.11: Add 'SC_MINSIGSTKSZ' name.

The following data values are used to support path manipulation operations. These are defined for all platforms.

Higher-level operations on pathnames are defined in the [os.path](https://docs.python.org/3/library/os.path.html#module-os.path) module.   os.curdir

The constant string used by the operating system to refer to the current directory. This is '.' for Windows and POSIX. Also available via [os.path](https://docs.python.org/3/library/os.path.html#module-os.path).    os.pardir

The constant string used by the operating system to refer to the parent directory. This is '..' for Windows and POSIX. Also available via [os.path](https://docs.python.org/3/library/os.path.html#module-os.path).    os.sep

## Miscellaneous System Information   os.confstr(name, /) (cont. 2)

The character used by the operating system to separate pathname components. This is '/' for POSIX and '\\' for Windows. Note that knowing this is not sufficient to be able to parse or concatenate pathnames — use [os.path.split()](https://docs.python.org/3/library/os.path.html#os.path.split) and [os.path.join()](https://docs.python.org/3/library/os.path.html#os.path.join) — but it is occasionally useful. Also available via [os.path](https://docs.python.org/3/library/os.path.html#module-os.path).    os.altsep

An alternative character used by the operating system to separate pathname components, or None if only one separator character exists. This is set to '/' on Windows systems where sep is a backslash. Also available via [os.path](https://docs.python.org/3/library/os.path.html#module-os.path).    os.extsep

The character which separates the base filename from the extension; for example, the '.' in os.py. Also available via [os.path](https://docs.python.org/3/library/os.path.html#module-os.path).    os.pathsep

The character conventionally used by the operating system to separate search path components (as in PATH), such as ':' for POSIX or ';' for Windows. Also available via [os.path](https://docs.python.org/3/library/os.path.html#module-os.path).    os.defpath

The default search path used by exec*p* and spawn*p* if the environment doesn’t have a 'PATH' key. Also available via [os.path](https://docs.python.org/3/library/os.path.html#module-os.path).    os.linesep

The string used to separate (or, rather, terminate) lines on the current platform. This may be a single character, such as '\n' for POSIX, or multiple characters, for example, '\r\n' for Windows. Do not use os.linesep as a line terminator when writing files opened in text mode (the default); use a single '\n' instead, on all platforms.    os.devnull

The file path of the null device. For example: '/dev/null' for POSIX, 'nul' for Windows. Also available via [os.path](https://docs.python.org/3/library/os.path.html#module-os.path).    os.RTLD_LAZY  os.RTLD_NOW  os.RTLD_GLOBAL  os.RTLD_LOCAL  os.RTLD_NODELETE  os.RTLD_NOLOAD  os.RTLD_DEEPBIND
