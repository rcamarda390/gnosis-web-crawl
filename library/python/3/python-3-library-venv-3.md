---
title: "venv — Creation of virtual environments: Creating virtual environments (cont. 2)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/venv.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use venv — Creation of virtual environments: Creating virtual environments (cont. 2)."
relates_to:
  - by-subject/python/3/python-3-library-venv.md
  - by-subject/python/3/python-3-library-venv-2.md
  - by-subject/python/3/python-3-library-venv-4.md
---

# venv — Creation of virtual environments

> Source: https://docs.python.org/3/library/venv.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use venv — Creation of virtual environments: Creating virtual environments (cont. 2).

## Creating virtual environments (cont. 2)

Unless the --without-pip option is given, [ensurepip](https://docs.python.org/3/library/ensurepip.html#module-ensurepip) will be invoked to bootstrap pip into the virtual environment.

Multiple paths can be given to venv, in which case an identical virtual environment will be created, according to the given options, at each provided path.

## How venvs work

When a Python interpreter is running from a virtual environment, [sys.prefix](by-subject/python/3/python-3-library-sys.md) and [sys.exec_prefix](by-subject/python/3/python-3-library-sys.md) point to the directories of the virtual environment, whereas [sys.base_prefix](by-subject/python/3/python-3-library-sys.md) and [sys.base_exec_prefix](by-subject/python/3/python-3-library-sys.md) point to those of the base Python used to create the environment. It is sufficient to check sys.prefix != sys.base_prefix to determine if the current interpreter is running from a virtual environment.

A virtual environment may be “activated” using a script in its binary directory (bin on POSIX; Scripts on Windows). This will prepend that directory to your PATH, so that running python will invoke the environment’s Python interpreter and you can run installed scripts without having to use their full path. The invocation of the activation script is platform-specific (<venv> must be replaced by the path to the directory containing the virtual environment):

|  Platform |   Shell |   Command to activate virtual environment |
|  POSIX |   bash/zsh |   $ source <venv>/bin/activate |
|  fish |   $ source <venv>/bin/activate.fish |
|  csh/tcsh |   $ source <venv>/bin/activate.csh |
|  pwsh |   $ <venv>/bin/Activate.ps1 |
|  Windows |   cmd.exe |   C:\> <venv>\Scripts\activate.bat |
|  PowerShell |   PS C:\> <venv>\Scripts\Activate.ps1 |

Added in version 3.4: fish and csh activation scripts.

Added in version 3.8: PowerShell activation scripts installed under POSIX for PowerShell Core support.

You don’t specifically need to activate a virtual environment, as you can just specify the full path to that environment’s Python interpreter when invoking Python. Furthermore, all scripts installed in the environment should be runnable without activating it.

## How venvs work (cont. 1)

In order to achieve this, scripts installed into virtual environments have a “shebang” line which points to the environment’s Python interpreter, #!/<path-to-venv>/bin/python. This means that the script will run with that interpreter regardless of the value of PATH. On Windows, “shebang” line processing is supported if you have the [Python install manager](https://docs.python.org/3/using/windows.html#launcher) installed. Thus, double-clicking an installed script in a Windows Explorer window should run it with the correct interpreter without the environment needing to be activated or on the PATH.

When a virtual environment has been activated, the VIRTUAL_ENV environment variable is set to the path of the environment. Since explicitly activating a virtual environment is not required to use it, VIRTUAL_ENV cannot be relied upon to determine whether a virtual environment is being used.

Warning

Because scripts installed in environments should not expect the environment to be activated, their shebang lines contain the absolute paths to their environment’s interpreters. Because of this, environments are inherently non-portable, in the general case. You should always have a simple means of recreating an environment (for example, if you have a requirements file requirements.txt, you can invoke pip install -r requirements.txt using the environment’s pip to install all of the packages needed by the environment). If for any reason you need to move the environment to a new location, you should recreate it at the desired location and delete the one at the old location. If you move an environment because you moved a parent directory of it, you should recreate the environment in its new location. Otherwise, software installed into the environment may not work as expected.

You can deactivate a virtual environment by typing deactivate in your shell. The exact mechanism is platform-specific and is an internal implementation detail (typically, a script or shell function will be used).
