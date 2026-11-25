---
title: "venv — Creation of virtual environments: API (cont. 4)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/venv.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use venv — Creation of virtual environments: API (cont. 4)."
relates_to:
  - by-subject/python/3/python-3-library-venv.md
  - by-subject/python/3/python-3-library-venv-5.md
  - by-subject/python/3/python-3-library-venv-7.md
---

# venv — Creation of virtual environments

> Source: https://docs.python.org/3/library/venv.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use venv — Creation of virtual environments: API (cont. 4).

## API (cont. 4)

path is the path to a directory that should contain subdirectories common, posix, nt; each containing scripts destined for the bin directory in the environment. The contents of common and the directory corresponding to [os.name](by-subject/python/3/python-3-library-os.md) are copied after some text replacement of placeholders:
- __VENV_DIR__ is replaced with the absolute path of the environment directory.
- __VENV_NAME__ is replaced with the environment name (final path segment of environment directory).
- __VENV_PROMPT__ is replaced with the prompt (the environment name surrounded by parentheses and with a following space)
- __VENV_BIN_NAME__ is replaced with the name of the bin directory (either bin or Scripts).
- __VENV_PYTHON__ is replaced with the absolute path of the environment’s executable.

The directories are allowed to exist (for when an existing environment is being upgraded).    create_git_ignore_file(context)

Creates a .gitignore file within the virtual environment that causes the entire directory to be ignored by the Git source control manager.

Added in version 3.13.

Changed in version 3.7.2: Windows now uses redirector scripts for python[w].exe instead of copying the actual binaries. In 3.7.2 only setup_python() does nothing unless running from a build in the source tree.

Changed in version 3.7.3: Windows copies the redirector scripts as part of setup_python() instead of setup_scripts(). This was not the case in 3.7.2. When using symlinks, the original executables will be linked.

There is also a module-level convenience function:   venv.create(env_dir, system_site_packages=False, clear=False, symlinks=False, with_pip=False, prompt=None, upgrade_deps=False, *, scm_ignore_files=frozenset())

Create an EnvBuilder with the given keyword arguments, and call its create() method with the env_dir argument.

Added in version 3.3.

## API (cont. 5)

Changed in version 3.4: Added the with_pip parameter

Changed in version 3.6: Added the prompt parameter

Changed in version 3.9: Added the upgrade_deps parameter

Changed in version 3.13: Added the scm_ignore_files parameter

## An example of extending EnvBuilder

The following script shows how to extend EnvBuilder by implementing a subclass which installs setuptools and pip into a created virtual environment:
