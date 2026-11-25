---
title: "1. Command line and environment: 1.2. Environment variables (cont. 10)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/using/cmdline.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use 1. Command line and environment: 1.2. Environment variables (cont. 10)."
relates_to:
  - by-subject/python/3/python-3-using-cmdline.md
  - by-subject/python/3/python-3-using-cmdline-13.md
  - by-subject/python/3/python-3-using-cmdline-15.md
---

# 1. Command line and environment

> Source: https://docs.python.org/3/using/cmdline.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 1. Command line and environment: 1.2. Environment variables (cont. 10).

## 1.2. Environment variables (cont. 10)

If this environment variable is set to a non-empty string, enable [Python Development Mode](https://docs.python.org/3/library/devmode.html#devmode), introducing additional runtime checks that are too expensive to be enabled by default. This is equivalent to setting the -X dev option.

Added in version 3.7.     PYTHONUTF8

If set to 1, enable the [Python UTF-8 Mode](by-subject/python/3/python-3-library-os.md).

If set to 0, disable the [Python UTF-8 Mode](by-subject/python/3/python-3-library-os.md).

Setting any other non-empty string causes an error during interpreter initialisation.

Added in version 3.7.     PYTHONWARNDEFAULTENCODING

If this environment variable is set to a non-empty string, issue a [EncodingWarning](https://docs.python.org/3/builtins/exceptions.html#EncodingWarning) when the locale-specific default encoding is used.

See [Opt-in EncodingWarning](by-subject/python/3/python-3-library-io.md) for details.

Added in version 3.10.     PYTHONNODEBUGRANGES

If this variable is set, it disables the inclusion of the tables mapping extra location information (end line, start column offset and end column offset) to every instruction in code objects. This is useful when smaller code objects and pyc files are desired as well as suppressing the extra visual location indicators when the interpreter displays tracebacks.

Added in version 3.11.     PYTHONPERFSUPPORT

If this variable is set to a nonzero value, it enables support for the Linux perf profiler so Python calls can be detected by it.

If set to 0, disable Linux perf profiler support.

See also the -X perf command-line option and [Python support for the perf map compatible profilers](https://docs.python.org/3/howto/perf_profiling.html#perf-profiling).

Added in version 3.12.     PYTHON_PERF_JIT_SUPPORT

If this variable is set to a nonzero value, it enables support for the Linux perf profiler so Python calls can be detected by it using DWARF information.

If set to 0, disable Linux perf profiler support.

## 1.2. Environment variables (cont. 11)

See also the -X perf_jit command-line option and [Python support for the perf map compatible profilers](https://docs.python.org/3/howto/perf_profiling.html#perf-profiling).

Added in version 3.13.     PYTHON_DISABLE_REMOTE_DEBUG

If this variable is set to a non-empty string, it disables the remote debugging feature described in [PEP 768](https://peps.python.org/pep-0768/). This includes both the functionality to schedule code for execution in another process and the functionality to receive code for execution in the current process.

See also the -X disable-remote-debug command-line option.

Added in version 3.14.     PYTHON_CPU_COUNT

If this variable is set to a positive integer, it overrides the return values of [os.cpu_count()](by-subject/python/3/python-3-library-os.md) and [os.process_cpu_count()](by-subject/python/3/python-3-library-os.md).

See also the -X cpu_count command-line option.

Added in version 3.13.     PYTHON_FROZEN_MODULES

If this variable is set to on or off, it determines whether or not frozen modules are ignored by the import machinery. A value of on means they get imported and off means they are ignored. The default is on for non-debug builds (the normal case) and off for debug builds. Note that the importlib_bootstrap and importlib_bootstrap_external frozen modules are always used, even if this flag is set to off.

See also the -X frozen_modules command-line option.

Added in version 3.13.     PYTHON_COLORS

If this variable is set to 1, the interpreter will colorize various kinds of output. Setting it to 0 deactivates this behavior. See also Controlling color.

Added in version 3.13.     PYTHON_BASIC_REPL

If this variable is set to any value, the interpreter will not attempt to load the Python-based [REPL](https://docs.python.org/3/glossary.html#term-REPL) that requires [readline](https://docs.python.org/3/library/readline.html#module-readline), and will instead use the traditional parser-based REPL.
