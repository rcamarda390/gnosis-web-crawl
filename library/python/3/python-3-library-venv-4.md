---
title: "venv — Creation of virtual environments: API"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/venv.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use venv — Creation of virtual environments: API."
relates_to:
  - by-subject/python/3/python-3-library-venv.md
  - by-subject/python/3/python-3-library-venv-3.md
  - by-subject/python/3/python-3-library-venv-5.md
---

# venv — Creation of virtual environments

> Source: https://docs.python.org/3/library/venv.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use venv — Creation of virtual environments: API.

## API

The high-level method described above makes use of a simple API which provides mechanisms for third-party virtual environment creators to customize environment creation according to their needs, the EnvBuilder class.   class venv.EnvBuilder(system_site_packages=False, clear=False, symlinks=False, upgrade=False, with_pip=False, prompt=None, upgrade_deps=False, *, scm_ignore_files=frozenset())

The EnvBuilder class accepts the following keyword arguments on instantiation:
- system_site_packages – a boolean value indicating that the system Python site-packages should be available to the environment (defaults to False).
- clear – a boolean value which, if true, will delete the contents of any existing target directory, before creating the environment.
- symlinks – a boolean value indicating whether to attempt to symlink the Python binary rather than copying.
- upgrade – a boolean value which, if true, will upgrade an existing environment with the running Python - for use when that Python has been upgraded in-place (defaults to False).
- with_pip – a boolean value which, if true, ensures pip is installed in the virtual environment. This uses [ensurepip](https://docs.python.org/3/library/ensurepip.html#module-ensurepip) with the --default-pip option.
- prompt – a string to be used after virtual environment is activated (defaults to None which means directory name of the environment would be used). If the special string "." is provided, the basename of the current directory is used as the prompt.
- upgrade_deps – Update the base venv modules to the latest on PyPI
- scm_ignore_files – Create ignore files based for the specified source control managers (SCM) in the iterable. Support is defined by having a method named create_{scm}_ignore_file. The only value supported by default is "git" via create_git_ignore_file().

Changed in version 3.4: Added the with_pip parameter

Changed in version 3.6: Added the prompt parameter

## API (cont. 1)

Changed in version 3.9: Added the upgrade_deps parameter

Changed in version 3.13: Added the scm_ignore_files parameter

EnvBuilder may be used as a base class.   create(env_dir)

Create a virtual environment by specifying the target directory (absolute or relative to the current directory) which is to contain the virtual environment. The create method will either create the environment in the specified directory, or raise an appropriate exception.

The create method of the EnvBuilder class illustrates the hooks available for subclass customization:

```
def create(self, env_dir):
    """
    Create a virtualized Python environment in a directory.
    env_dir is the target directory to create an environment in.
    """
    env_dir = os.path.abspath(env_dir)
    context = self.ensure_directories(env_dir)
    self.create_configuration(context)
    self.setup_python(context)
    self.setup_scripts(context)
    self.post_setup(context)

```

Each of the methods ensure_directories(), create_configuration(), setup_python(), setup_scripts() and post_setup() can be overridden.    ensure_directories(env_dir)

Creates the environment directory and all necessary subdirectories that don’t already exist, and returns a context object. This context object is just a holder for attributes (such as paths) for use by the other methods. If the EnvBuilder is created with the arg clear=True, contents of the environment directory will be cleared and then all necessary subdirectories will be recreated.
