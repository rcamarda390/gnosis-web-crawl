---
title: "1. Command line and environment: 1.1.3. Miscellaneous options   -b (cont. 7)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/using/cmdline.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use 1. Command line and environment: 1.1.3. Miscellaneous options   -b (cont. 7)."
relates_to:
  - by-subject/python/3/python-3-using-cmdline.md
  - by-subject/python/3/python-3-using-cmdline-6.md
  - by-subject/python/3/python-3-using-cmdline-8.md
---

# 1. Command line and environment

> Source: https://docs.python.org/3/using/cmdline.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 1. Command line and environment: 1.1.3. Miscellaneous options   -b (cont. 7).

## 1.1.3. Miscellaneous options   -b (cont. 7)

Added in version 3.10.
- -X no_debug_ranges disables the inclusion of the tables mapping extra location information (end line, start column offset and end column offset) to every instruction in code objects. This is useful when smaller code objects and pyc files are desired as well as suppressing the extra visual location indicators when the interpreter displays tracebacks. See also PYTHONNODEBUGRANGES.

Added in version 3.11.
- -X frozen_modules determines whether or not frozen modules are ignored by the import machinery. A value of on means they get imported and off means they are ignored. The default is on if this is an installed Python (the normal case). If it’s under development (running from the source tree) then the default is off. Note that the importlib_bootstrap and importlib_bootstrap_external frozen modules are always used, even if this flag is set to off. See also PYTHON_FROZEN_MODULES.

Added in version 3.11.
- -X perf enables support for the Linux perf profiler. When this option is provided, the perf profiler will be able to report Python calls. This option is only available on some platforms and will do nothing if is not supported on the current system. The default value is “off”. See also PYTHONPERFSUPPORT and [Python support for the perf map compatible profilers](https://docs.python.org/3/howto/perf_profiling.html#perf-profiling).

Added in version 3.12.
- -X perf_jit enables support for the Linux perf profiler with DWARF support. When this option is provided, the perf profiler will be able to report Python calls using DWARF information. This option is only available on some platforms and will do nothing if is not supported on the current system. The default value is “off”. See also PYTHON_PERF_JIT_SUPPORT and [Python support for the perf map compatible profilers](https://docs.python.org/3/howto/perf_profiling.html#perf-profiling).

## 1.1.3. Miscellaneous options   -b (cont. 8)

Added in version 3.13.
- -X disable-remote-debug disables the remote debugging support as described in [PEP 768](https://peps.python.org/pep-0768/). This includes both the functionality to schedule code for execution in another process and the functionality to receive code for execution in the current process.

This option is only available on some platforms and will do nothing if is not supported on the current system. See also PYTHON_DISABLE_REMOTE_DEBUG and [PEP 768](https://peps.python.org/pep-0768/).

Added in version 3.14.
- -X cpu_count=n overrides [os.cpu_count()](by-subject/python/3/python-3-library-os.md), [os.process_cpu_count()](by-subject/python/3/python-3-library-os.md), and [multiprocessing.cpu_count()](https://docs.python.org/3/library/multiprocessing.html#multiprocessing.cpu_count). n must be greater than or equal to 1. This option may be useful for users who need to limit CPU resources of a container system. See also PYTHON_CPU_COUNT. If n is default, nothing is overridden.

Added in version 3.13.
- -X presite=module or -X presite=module:func specifies an entry point that should be executed before the [site](https://docs.python.org/3/library/site.html#module-site) module is executed and before the [__main__](https://docs.python.org/3/library/__main__.html#module-__main__) module exists. Therefore, the imported module isn’t __main__. This can be used to execute code early during Python initialization. Python needs to be [built in debug mode](https://docs.python.org/3/using/configure.html#debug-build) for this option to exist. See also PYTHON_PRESITE.

Changed in version 3.15: Accept also module:func entry point format.

Added in version 3.13.
- -X gil=0,1 forces the GIL to be disabled or enabled, respectively. Setting to 0 is only available in builds configured with [--disable-gil](https://docs.python.org/3/using/configure.html#cmdoption-disable-gil). See also PYTHON_GIL and [Free-threaded CPython](https://docs.python.org/3/whatsnew/3.13.html#whatsnew313-free-threaded-cpython).
