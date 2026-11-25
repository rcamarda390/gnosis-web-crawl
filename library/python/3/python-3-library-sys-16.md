---
title: "sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 31)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sys.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 31)."
relates_to:
  - by-subject/python/3/python-3-library-sys.md
  - by-subject/python/3/python-3-library-sys-15.md
  - by-subject/python/3/python-3-library-sys-17.md
---

# sys — System-specific parameters and functions

> Source: https://docs.python.org/3/library/sys.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 31).

## sys — System-specific parameters and functions (continued 31)

A list of [meta path finder](https://docs.python.org/3/glossary.html#term-meta-path-finder) objects that have their [find_spec()](https://docs.python.org/3/library/importlib.html#importlib.abc.MetaPathFinder.find_spec) methods called to see if one of the objects can find the module to be imported. By default, it holds entries that implement Python’s default import semantics. The find_spec() method is called with at least the absolute name of the module being imported. If the module to be imported is contained in a package, then the parent package’s [__path__](https://docs.python.org/3/reference/datamodel.html#module.__path__) attribute is passed in as a second argument. The method returns a [module spec](https://docs.python.org/3/glossary.html#term-module-spec), or None if the module cannot be found.

See also  [importlib.abc.MetaPathFinder](https://docs.python.org/3/library/importlib.html#importlib.abc.MetaPathFinder)

The abstract base class defining the interface of finder objects on meta_path.  [importlib.machinery.ModuleSpec](https://docs.python.org/3/library/importlib.html#importlib.machinery.ModuleSpec)

The concrete class which [find_spec()](https://docs.python.org/3/library/importlib.html#importlib.abc.MetaPathFinder.find_spec) should return instances of.

Changed in version 3.4: [Module specs](https://docs.python.org/3/glossary.html#term-module-spec) were introduced in Python 3.4, by [PEP 451](https://peps.python.org/pep-0451/).

Changed in version 3.12: Removed the fallback that looked for a find_module() method if a meta_path entry didn’t have a [find_spec()](https://docs.python.org/3/library/importlib.html#importlib.abc.MetaPathFinder.find_spec) method.     sys.modules

This is a dictionary that maps module names to modules which have already been loaded. This can be manipulated to force reloading of modules and other tricks. However, replacing the dictionary will not necessarily work as expected and deleting essential items from the dictionary may cause Python to fail. If you want to iterate over this global dictionary always use sys.modules.copy() or tuple(sys.modules) to avoid exceptions as its size may change during iteration as a side effect of code or activity in other threads.    sys.orig_argv

## sys — System-specific parameters and functions (continued 32)

The list of the original command line arguments passed to the Python executable.

The elements of sys.orig_argv are the arguments to the Python interpreter, while the elements of sys.argv are the arguments to the user’s program. Arguments consumed by the interpreter itself will be present in sys.orig_argv and missing from sys.argv.

Added in version 3.10.     sys.path

A list of strings that specifies the search path for modules. Initialized from the environment variable [PYTHONPATH](by-subject/python/3/python-3-using-cmdline.md), plus an installation-dependent default.

By default, as initialized upon program startup, a potentially unsafe path is prepended to sys.path (before the entries inserted as a result of [PYTHONPATH](by-subject/python/3/python-3-using-cmdline.md)):
- python -m module command line: prepend the current working directory.
- python script.py command line: prepend the script’s directory. If it’s a symbolic link, resolve symbolic links.
- python -c code and python (REPL) command lines: prepend an empty string, which means the current working directory.

To not prepend this potentially unsafe path, use the [-P](by-subject/python/3/python-3-using-cmdline.md) command line option or the [PYTHONSAFEPATH](by-subject/python/3/python-3-using-cmdline.md) environment variable.

A program is free to modify this list for its own purposes. Only strings should be added to sys.path; all other data types are ignored during import.

See also
- Module [site](https://docs.python.org/3/library/site.html#module-site) This describes how to use .pth files to extend sys.path.      sys._path0

Path prepended to sys.path at Python startup:
- Current directory if running a module with python -m module command line.
- Script’s directory if running a script with python script.py.
- Otherwise an empty string, which means the current working directory, for python -c code or python (REPL) command line.
