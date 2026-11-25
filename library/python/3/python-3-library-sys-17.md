---
title: "sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 33)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sys.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 33)."
relates_to:
  - by-subject/python/3/python-3-library-sys.md
  - by-subject/python/3/python-3-library-sys-16.md
  - by-subject/python/3/python-3-library-sys-18.md
---

# sys — System-specific parameters and functions

> Source: https://docs.python.org/3/library/sys.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 33).

## sys — System-specific parameters and functions (continued 33)

If [-P](by-subject/python/3/python-3-using-cmdline.md) or [-I](by-subject/python/3/python-3-using-cmdline.md) command line options are used or if [PYTHONSAFEPATH](by-subject/python/3/python-3-using-cmdline.md) environment variable is used, sys._path0 is None and sys.path is left unchanged.

Added in version 3.15.2 (unreleased).     sys.path_hooks

A list of callables that take a path argument to try to create a [finder](https://docs.python.org/3/glossary.html#term-finder) for the path. If a finder can be created, it is to be returned by the callable, else raise [ImportError](https://docs.python.org/3/builtins/exceptions.html#ImportError).

Originally specified in [PEP 302](https://peps.python.org/pep-0302/).    sys.path_importer_cache

A dictionary acting as a cache for [finder](https://docs.python.org/3/glossary.html#term-finder) objects. The keys are paths that have been passed to sys.path_hooks and the values are the finders that are found. If a path is a valid file system path but no finder is found on sys.path_hooks then None is stored.

Originally specified in [PEP 302](https://peps.python.org/pep-0302/).    sys.platform

A string containing a platform identifier. Known values are:

|  System |   platform value |
|  AIX |   'aix' |
|  Android |   'android' |
|  Emscripten |   'emscripten' |
|  FreeBSD |   'freebsd' |
|  iOS |   'ios' |
|  Linux |   'linux' |
|  macOS |   'darwin' |
|  Windows |   'win32' |
|  Windows/Cygwin |   'cygwin' |
|  WASI |   'wasi' |

On Unix systems not listed in the table, the value is the lowercased OS name as returned by uname -s, with the first part of the version as returned by uname -r appended, e.g. 'sunos5', at the time when Python was built. Unless you want to test for a specific system version, it is therefore recommended to use the following idiom:

```
if sys.platform.startswith('sunos'):
    # SunOS-specific code here...

```

Changed in version 3.3: On Linux, sys.platform doesn’t contain the major version anymore. It is always 'linux', instead of 'linux2' or 'linux3'.

## sys — System-specific parameters and functions (continued 34)

Changed in version 3.8: On AIX, sys.platform doesn’t contain the major version anymore. It is always 'aix', instead of 'aix5' or 'aix7'.

Changed in version 3.13: On Android, sys.platform now returns 'android' rather than 'linux'.

Changed in version 3.14: On FreeBSD, sys.platform doesn’t contain the major version anymore. It is always 'freebsd', instead of 'freebsd13' or 'freebsd14'.

See also

[os.name](by-subject/python/3/python-3-library-os.md) has a coarser granularity. [os.uname()](by-subject/python/3/python-3-library-os.md) gives system-dependent version information.

The [platform](https://docs.python.org/3/library/platform.html#module-platform) module provides detailed checks for the system’s identity.     sys.platlibdir

Name of the platform-specific library directory. It is used to build the path of standard library and the paths of installed extension modules.

It is equal to "lib" on most platforms. On Fedora and SuSE, it is equal to "lib64" on 64-bit platforms which gives the following sys.path paths (where X.Y is the Python major.minor version):
- /usr/lib64/pythonX.Y/: Standard library (like os.py of the [os](by-subject/python/3/python-3-library-os.md) module)
- /usr/lib64/pythonX.Y/lib-dynload/: C extension modules of the standard library (like the [errno](https://docs.python.org/3/library/errno.html#module-errno) module, the exact filename is platform specific)
- /usr/lib/pythonX.Y/site-packages/ (always use lib, not sys.platlibdir): Third-party modules
- /usr/lib64/pythonX.Y/site-packages/: C extension modules of third-party packages

Added in version 3.9.     sys.prefix

A string giving the site-specific directory prefix where the platform independent Python files are installed; on Unix, the default is /usr/local. This can be set at build time with the [--prefix](https://docs.python.org/3/using/configure.html#cmdoption-prefix) argument to the configure script. See [Installation paths](https://docs.python.org/3/library/sysconfig.html#installation-paths) for derived paths.

Note
