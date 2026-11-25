---
title: "Building and installing the AWS CLI from source: Install location"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-source-install.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Building and installing the AWS CLI from source: Install location."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-source-install.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-source-install-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-source-install-7.md
---

# Building and installing the AWS CLI from source

> Source: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-source-install.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Building and installing the AWS CLI from source: Install location.

## Install location

<a name="source-getting-started-install-config-location"></a>

The source installation of the AWS CLI uses two configurable directories to install the AWS CLI:
+ libdir - Parent directory where the AWS CLI will be installed. The path to the AWS CLI installation is /aws-cli. The default libdir value for Linux and macOS is /usr/local/lib making the default installation directory {{/usr/local/lib}}/aws-cli
+ bindir - Directory where the AWS CLI executables are installed. The default location is /usr/local/bin.

The following configure options control the directories used:
+ --prefix - Sets the directory prefix to use for the installation. The default value for Linux and macOS is /usr/local.
+ --libdir - Sets the libdir to use for installing the AWS CLI. The default value is <prefix-value>/lib. If both --libdir and --prefix are not specified, the default for Linux and macOS is /usr/local/lib/.
+ --bindir - Sets the bindir to use for installing the AWS CLI aws and aws_completer executables. The default value is <prefix-value>/bin. If both bindir and --prefix are not specified, the default for Linux and macOS is /usr/local/bin/.

#### [ Linux and macOS ]

The following command example uses the --prefix option to do a local user install of the AWS CLI. This command installs the AWS CLI in $HOME/.local/lib/aws-cli and the executables in $HOME/.local/bin:

```
$ ./configure {{--prefix=$HOME/.local}}
```

The following command example uses the --libdir option to install the AWS CLI as an add-on application in the /opt directory. This command installs the AWS CLI at /opt/aws-cli and the executables at their default location of /usr/local/bin.

```
$ ./configure {{--libdir=/opt}}
```

#### [ Windows PowerShell ]

The following command example uses the --prefix option to do a local user install of the AWS CLI. This command installs the AWS CLI in $HOME/.local/lib/aws-cli and the executables in $HOME/.local/bin:

## Install location (cont. 1)

```
$ C:\msys64\usr\bin\bash -lc "./configure {{--prefix='C:\Program Files\AWSCLI'}}"
```

The following command example uses the --libdir option to install the AWS CLI as an add-on application in the /opt directory. This command installs the AWS CLI at C:\Program Files\AWSCLI\opt\aws-cli.

## Python interpreter

<a name="source-getting-started-install-config-interpreter"></a>

Note
It is highly recommended to specify the Python interpreter when installing for Windows.

The ./configure script automatically selects an installed Python 3.8 or later interpreter to use in building and running the AWS CLI using the [AM_PATH_PYTHON](https://www.gnu.org/software/automake/manual/html_node/Python.html) Autoconf macro.

The Python interpreter to use can be explicitly set using the PYTHON environment variable when running the configure script:

#### [ Linux and macOS ]

```
$ PYTHON={{/path/to/python}} ./configure
```

#### [ Windows PowerShell ]

```
PS C:\> C:\msys64\usr\bin\bash -lc "PYTHON='{{C:\path\to\python}}' ./configure"
```

## Downloading dependencies

<a name="source-getting-started-install-config-dependencies"></a>

By default, it is required that all build and runtime dependencies of the AWS CLI are already installed on the system. This includes any Python library dependencies. All dependencies are checked when the configure script is run, and if the system is missing any Python dependencies, the configure script errors out.

The following code example errors out when your system is missing dependencies:

#### [ Linux and macOS ]
