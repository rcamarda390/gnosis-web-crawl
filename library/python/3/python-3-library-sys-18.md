---
title: "sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 35)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sys.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 35)."
relates_to:
  - by-subject/python/3/python-3-library-sys.md
  - by-subject/python/3/python-3-library-sys-17.md
  - by-subject/python/3/python-3-library-sys-19.md
---

# sys — System-specific parameters and functions

> Source: https://docs.python.org/3/library/sys.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 35).

## sys — System-specific parameters and functions (continued 35)

If a [virtual environment](by-subject/python/3/python-3-library-venv.md) is in effect, this prefix will point to the virtual environment. The value for the Python installation will still be available, via base_prefix. Refer to [Virtual Environments](https://docs.python.org/3/library/sys_path_init.html#sys-path-init-virtual-environments) for more information.

Changed in version 3.14: When running under a [virtual environment](by-subject/python/3/python-3-library-venv.md), prefix and exec_prefix are now set to the virtual environment prefix by the [path initialization](https://docs.python.org/3/library/sys_path_init.html#sys-path-init), instead of [site](https://docs.python.org/3/library/site.html#module-site). This means that prefix and exec_prefix always point to the virtual environment, even when site is disabled ([-S](by-subject/python/3/python-3-using-cmdline.md)).     sys.ps1  sys.ps2

Strings specifying the primary and secondary prompt of the interpreter. These are only defined if the interpreter is in interactive mode. Their initial values in this case are '>>> ' and '... '. If a non-string object is assigned to either variable, its [str()](https://docs.python.org/3/builtins/stdtypes.html#str) is re-evaluated each time the interpreter prepares to read a new interactive command; this can be used to implement a dynamic prompt.    sys.setdlopenflags(n)

Set the flags used by the interpreter for dlopen() calls, such as when the interpreter loads extension modules. Among other things, this will enable a lazy resolving of symbols when importing a module, if called as sys.setdlopenflags(0). To share symbols across extension modules, call as sys.setdlopenflags(os.RTLD_GLOBAL). Symbolic names for the flag values can be found in the [os](by-subject/python/3/python-3-library-os.md) module (RTLD_xxx constants, e.g. [os.RTLD_LAZY](by-subject/python/3/python-3-library-os.md)).

[Availability](https://docs.python.org/3/library/intro.html#availability): Unix.     sys.set_int_max_str_digits(maxdigits)

Set the [integer string conversion length limitation](https://docs.python.org/3/builtins/stdtypes.html#int-max-str-digits) used by this interpreter. See also get_int_max_str_digits().

## sys — System-specific parameters and functions (continued 36)

Added in version 3.11.     sys.set_lazy_imports(mode)

Sets the global lazy imports mode. The mode parameter must be one of the following strings:
- "normal": Only imports explicitly marked with the lazy keyword are lazy
- "all": All top-level imports become potentially lazy

This function is intended for advanced users who need to control lazy imports across their entire application. Library developers should generally not use this function as it affects the runtime execution of applications.

In addition to the mode, lazy imports can be controlled via the filter provided by set_lazy_imports_filter().

See also get_lazy_imports() and [PEP 810](https://peps.python.org/pep-0810/).

Added in version 3.15.     sys.set_lazy_imports_filter(filter)

Sets the lazy imports filter callback. The filter parameter must be a callable or None to clear the filter.

The filter function is called for every potentially lazy import to determine whether it should actually be lazy. It should have the following signature:

```
def filter(importing_module: str, imported_module: str,
           fromlist: tuple[str, ...] | None) -> bool

```

The function is called with three positional arguments:
- importing_module is the name of the module doing the import
- imported_module is the resolved name of the module being imported (for example, lazy from .spam import eggs passes package.spam)
- fromlist is the tuple of names being imported (for from ... import statements), or None for regular imports

The filter should return True to allow the import to be lazy, or False to force an eager import.

This is an advanced feature intended for specialized users who need fine-grained control over lazy import behavior.

See also get_lazy_imports_filter() and [PEP 810](https://peps.python.org/pep-0810/).

Added in version 3.15.     sys.setprofile(profilefunc)
