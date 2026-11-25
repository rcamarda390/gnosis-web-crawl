---
title: "sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 2)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sys.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 2)."
relates_to:
  - by-subject/python/3/python-3-library-sys.md
  - by-subject/python/3/python-3-library-sys-3.md
---

# sys — System-specific parameters and functions

> Source: https://docs.python.org/3/library/sys.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 2).

## sys — System-specific parameters and functions (continued 2)

Changed in version 3.8.1: Exceptions derived from [Exception](https://docs.python.org/3/builtins/exceptions.html#Exception) but not [RuntimeError](https://docs.python.org/3/builtins/exceptions.html#RuntimeError) are no longer suppressed.

CPython implementation detail: When tracing is enabled (see settrace()), Python hooks are only traced if the callable has a __cantrace__ member that is set to a true value. Otherwise, trace functions will skip the hook.     sys.argv

The list of command line arguments passed to a Python script. argv[0] is the script name (it is operating system dependent whether this is a full pathname or not). If the command was executed using the [-c](by-subject/python/3/python-3-using-cmdline.md) command line option to the interpreter, argv[0] is set to the string '-c'. If no script name was passed to the Python interpreter, argv[0] is the empty string.

To loop over the standard input, or the list of files given on the command line, see the [fileinput](https://docs.python.org/3/library/fileinput.html#module-fileinput) module.

See also sys.orig_argv.

Note

On Unix, command line arguments are passed by bytes from OS. Python decodes them with filesystem encoding and “surrogateescape” error handler. When you need original bytes, you can get it by [os.fsencode(arg) for arg in sys.argv].     sys.audit(event, *args)

Raise an auditing event and trigger any active auditing hooks. event is a string identifying the event, and args may contain optional arguments with more information about the event. The number and types of arguments for a given event are considered a public and stable API and should not be modified between releases.

For example, one auditing event is named os.chdir. This event has one argument called path that will contain the requested new working directory.

## sys — System-specific parameters and functions (continued 3)

sys.audit() will call the existing auditing hooks, passing the event name and arguments, and will re-raise the first exception from any hook. In general, if an exception is raised, it should not be handled and the process should be terminated as quickly as possible. This allows hook implementations to decide how to respond to particular events: they can merely log the event or abort the operation by raising an exception.

Hooks are added using the sys.addaudithook() or [PySys_AddAuditHook()](https://docs.python.org/3/c-api/sys.html#c.PySys_AddAuditHook) functions.

The native equivalent of this function is [PySys_Audit()](https://docs.python.org/3/c-api/sys.html#c.PySys_Audit). Using the native function is preferred when possible.

See the [audit events table](https://docs.python.org/3/library/audit_events.html#audit-events) for all events raised by CPython.

Added in version 3.8.     sys.base_exec_prefix

Equivalent to exec_prefix, but referring to the base Python installation.

When running under [Virtual Environments](https://docs.python.org/3/library/sys_path_init.html#sys-path-init-virtual-environments), exec_prefix gets overwritten to the virtual environment prefix. base_exec_prefix, conversely, does not change, and always points to the base Python installation. Refer to [Virtual Environments](https://docs.python.org/3/library/sys_path_init.html#sys-path-init-virtual-environments) for more information.

Added in version 3.3.     sys.base_prefix

Equivalent to prefix, but referring to the base Python installation.

When running under [virtual environment](by-subject/python/3/python-3-library-venv.md), prefix gets overwritten to the virtual environment prefix. base_prefix, conversely, does not change, and always points to the base Python installation. Refer to [Virtual Environments](https://docs.python.org/3/library/sys_path_init.html#sys-path-init-virtual-environments) for more information.

Added in version 3.3.     sys.byteorder
