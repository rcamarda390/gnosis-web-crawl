---
title: "sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 47)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sys.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 47)."
relates_to:
  - by-subject/python/3/python-3-library-sys.md
  - by-subject/python/3/python-3-library-sys-23.md
  - by-subject/python/3/python-3-library-sys-25.md
---

# sys — System-specific parameters and functions

> Source: https://docs.python.org/3/library/sys.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 47).

## sys — System-specific parameters and functions (continued 47)

The name and version of the thread library. It is a string, or None if this information is unknown.

Added in version 3.3.     sys.tracebacklimit

When this variable is set to an integer value, it determines the maximum number of levels of traceback information printed when an unhandled exception occurs. The default is 1000. When set to 0 or less, all traceback information is suppressed and only the exception type and value are printed.    sys.unraisablehook(unraisable, /)

Handle an unraisable exception.

Called when an exception has occurred but there is no way for Python to handle it. For example, when a destructor raises an exception or during garbage collection ([gc.collect()](https://docs.python.org/3/library/gc.html#gc.collect)).

The unraisable argument has the following attributes:
- exc_type: Exception type.
- exc_value: Exception value, can be None.
- exc_traceback: Exception traceback, can be None.
- err_msg: Error message, can be None.
- object: Object causing the exception, can be None.

The default hook formats err_msg and object as: f'{err_msg}: {object!r}'; use “Exception ignored in” error message if err_msg is None. Similar to the [traceback](https://docs.python.org/3/library/traceback.html#module-traceback) module, this adds color to exceptions by default. This can be disabled using [environment variables](by-subject/python/3/python-3-using-cmdline.md).

sys.unraisablehook() can be overridden to control how unraisable exceptions are handled.

Changed in version 3.15: Exceptions are now printed with colorful text.

See also

excepthook() which handles uncaught exceptions.

Warning

Storing exc_value using a custom hook can create a reference cycle. It should be cleared explicitly to break the reference cycle when the exception is no longer needed.

Storing object using a custom hook can resurrect it if it is set to an object which is being finalized. Avoid storing object after the custom hook completes to avoid resurrecting objects.

## sys — System-specific parameters and functions (continued 48)

Raise an auditing event sys.unraisablehook with arguments hook, unraisable when an exception that cannot be handled occurs. The unraisable object is the same as what will be passed to the hook. If no hook has been set, hook may be None.

Added in version 3.8.     sys.version

A string containing the version number of the Python interpreter plus additional information on the build number and compiler used. This string is displayed when the interactive interpreter is started. Do not extract version information out of it, rather, use version_info and the functions provided by the [platform](https://docs.python.org/3/library/platform.html#module-platform) module.    sys.api_version

The C API version, equivalent to the C macro [PYTHON_API_VERSION](https://docs.python.org/3/c-api/module.html#c.PYTHON_API_VERSION). Defined for backwards compatibility.

Currently, this constant is not updated in new Python versions, and is not useful for versioning. This may change in the future.    sys.version_info

A tuple containing the five components of the version number: major, minor, micro, releaselevel, and serial. All values except releaselevel are integers; the release level is 'alpha', 'beta', 'candidate', or 'final'. The version_info value corresponding to the Python version 2.0 is (2, 0, 0, 'final', 0). The components can also be accessed by name, so sys.version_info[0] is equivalent to sys.version_info.major and so on.

Changed in version 3.1: Added named component attributes.     sys.warnoptions

This is an implementation detail of the warnings framework; do not modify this value. Refer to the [warnings](https://docs.python.org/3/library/warnings.html#module-warnings) module for more information on the warnings framework.    sys.winver
