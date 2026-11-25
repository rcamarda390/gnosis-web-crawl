---
title: "venv — Creation of virtual environments: API (cont. 2)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/venv.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use venv — Creation of virtual environments: API (cont. 2)."
relates_to:
  - by-subject/python/3/python-3-library-venv.md
  - by-subject/python/3/python-3-library-venv-4.md
  - by-subject/python/3/python-3-library-venv-6.md
---

# venv — Creation of virtual environments

> Source: https://docs.python.org/3/library/venv.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use venv — Creation of virtual environments: API (cont. 2).

## API (cont. 2)

The returned context object is a [types.SimpleNamespace](https://docs.python.org/3/library/types.html#types.SimpleNamespace) with the following attributes:
- env_dir - The location of the virtual environment. Used for __VENV_DIR__ in activation scripts (see install_scripts()).
- env_name - The name of the virtual environment. Used for __VENV_NAME__ in activation scripts (see install_scripts()).
- prompt - The prompt to be used by the activation scripts. Used for __VENV_PROMPT__ in activation scripts (see install_scripts()).
- executable - The underlying Python executable used by the virtual environment. This takes into account the case where a virtual environment is created from another virtual environment.
- inc_path - The include path for the virtual environment.
- lib_path - The purelib path for the virtual environment.
- platlib_path - The platlib path for the virtual environment.
- bin_path - The script path for the virtual environment.
- bin_name - The name of the script path relative to the virtual environment location. Used for __VENV_BIN_NAME__ in activation scripts (see install_scripts()).
- env_exe - The name of the Python interpreter in the virtual environment. Used for __VENV_PYTHON__ in activation scripts (see install_scripts()).
- env_exec_cmd - The name of the Python interpreter, taking into account filesystem redirections. This can be used to run Python in the virtual environment.

Changed in version 3.11: The venv [sysconfig installation scheme](https://docs.python.org/3/library/sysconfig.html#installation-paths) is used to construct the paths of the created directories.

Changed in version 3.12: The attribute lib_path was added to the context, and the context object was documented.

Changed in version 3.15: The attribute platlib_path was added to the context.     create_configuration(context)

## API (cont. 3)

Creates the pyvenv.cfg configuration file in the environment.    setup_python(context)

Creates a copy or symlink to the Python executable in the environment. On POSIX systems, if a specific executable python3.x was used, symlinks to python and python3 will be created pointing to that executable, unless files with those names already exist.    setup_scripts(context)

Installs activation scripts appropriate to the platform into the virtual environment.    upgrade_dependencies(context)

Upgrades the core venv dependency packages (currently [pip](https://pypi.org/project/pip/)) in the environment. This is done by shelling out to the pip executable in the environment.

Added in version 3.9.

Changed in version 3.12: [setuptools](https://pypi.org/project/setuptools/) is no longer a core venv dependency.     post_setup(context)

A placeholder method which can be overridden in third party implementations to pre-install packages in the virtual environment or perform other post-creation steps.    install_scripts(context, path)

This method can be called from setup_scripts() or post_setup() in subclasses to assist in installing custom scripts into the virtual environment.
