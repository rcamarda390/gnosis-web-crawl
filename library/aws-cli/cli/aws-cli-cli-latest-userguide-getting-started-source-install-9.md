---
title: "Building and installing the AWS CLI from source: Step 3: Building the AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-source-install.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Building and installing the AWS CLI from source: Step 3: Building the AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-source-install.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-source-install-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-source-install-10.md
---

# Building and installing the AWS CLI from source

> Source: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-source-install.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Building and installing the AWS CLI from source: Step 3: Building the AWS CLI.

## Step 3: Building the AWS CLI

<a name="source-getting-started-install-build"></a>

Use the make command to build the AWS CLI using your configuration settings:

#### [ Linux and macOS ]

```
$ make
```

#### [ Windows PowerShell ]

```
PS C:\> C:\msys64\usr\bin\bash -lc "make"
```

Note
A virtual environment is created in the build directory using the Python [venv](by-subject/python/3/python-3-library-venv.md) module. The virtual environment is bootstraped with a [version of pip that is vendored in the Python standard library](https://docs.python.org/3/library/ensurepip.html).
Copies Python library dependencies. Depending on if the --with-download-deps flag is specified in the configure command, this step does one of the following:
The --with-download-deps is specified. Python dependencies are pip installed. This includes wheel, setuptools, and all AWS CLI runtime dependencies. If you are building the portable-exe, pyinstaller is installed. These requirements are all specified in lock files generated from [pip-compile](https://github.com/jazzband/pip-tools).
The --with-download-deps is not specified. Python libraries from the Python interpreter's site package plus any scripts (e.g. pyinstaller) are copied into the virtual environment being used for the build.
Runs pip install directly on the AWS CLI codebase to do an offline, in-tree build and install of the AWS CLI into the build virtual environment. This install uses the pip flags [--no-build-isolation ](https://pip.pypa.io/en/stable/cli/pip_install/#cmdoption-no-build-isolation), [--use-feature=in-tree-build ](https://pip.pypa.io/en/stable/cli/pip_install/#local-project-installs), [--no-cache-dir ](https://pip.pypa.io/en/stable/cli/pip_install/#caching), and [--no-index](https://pip.pypa.io/en/stable/cli/pip_install/#cmdoption-no-index).
(Optional) If the --install-type is set to portable-exe in the configure command, builds a standalone executable using [pyinstaller](https://www.pyinstaller.org/).

## Step 4: Installing the AWS CLI

<a name="source-getting-started-install-instructions"></a>

The make install command installs your built AWS CLI to the configured location on the system.

#### [ Linux and macOS ]

The following command example installs the AWS CLI using your configuration and build settings:

```
$ make install
```

#### [ Windows PowerShell ]

The following command example installs the AWS CLI using your configuration and build settings, then adds an environment variable with the path for the AWS CLI:

```
PS C:\> C:\msys64\usr\bin\bash -lc " make install "
PS C:\> $Env:PATH +=";C:\Program Files\AWSCLI\bin\"
```

The make install rule supports the [DESTDIR](https://www.gnu.org/software/make/manual/html_node/DESTDIR.html#DESTDIR) variable. When specified, this variable prefixes the specified path to the already configured installation path when installing the AWS CLI. By default, no value is set for this variable.

#### [ Linux and macOS ]

The following code example uses a --prefix=/usr/local flag for configuring an install location, and then alters that destination using DESTDIR={{/tmp/stage}} for the make install command. These commands result in the AWS CLI being installed at {{/tmp/stage/}}usr/local/lib/aws-cli and its executables located in {{/tmp/stage/}}usr/local/bin.

```
$ ./configure --prefix=/usr/local
$ make
$ make DESTDIR=/tmp/stage install
```

#### [ Windows PowerShell ]

The following code example uses a --prefix=\awscli flag for configuring an install location, and then alters that destination using DESTDIR={{C:\Program Files}} for the make install command. These commands result in the AWS CLI being installed at {{C:\Program Files}}\awscli.

```
$ ./configure --prefix=\awscli
$ make
$ make DESTDIR='C:\Program Files' install
```

## Step 4: Installing the AWS CLI (cont. 1)

Note
Moves one of the following to the configured install directory:
If the install type is system-sandbox, moves your built virtual environment.
If the install type is a portable-exe, moves your built standalone executable.
Creates symlinks for both the aws and aws_completer executables in your configured bin directory.
