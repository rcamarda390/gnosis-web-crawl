---
title: "Building and installing the AWS CLI from source: Downloading dependencies (cont. 3)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-source-install.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Building and installing the AWS CLI from source: Downloading dependencies (cont. 3)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-source-install.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-source-install-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-source-install-9.md
---

# Building and installing the AWS CLI from source

> Source: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-source-install.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Building and installing the AWS CLI from source: Downloading dependencies (cont. 3).

## Downloading dependencies (cont. 3)

To automatically install the required Python dependencies, use the --with-download-deps option. When using this flag, the build process does the following:
+ Skips the Python library dependencies check.
+ Configures the settings to download all required Python dependencies and use only the downloaded dependencies to build the AWS CLI during the make build.

The following configure command example uses the --with-download-deps option to download and use the Python dependencies:

#### [ Linux and macOS ]

```
$ ./configure {{--with-download-deps}}
```

#### [ Windows PowerShell ]

```
PS C:\> C:\msys64\usr\bin\bash -lc "./configure {{--with-download-deps}}"
```

## Install type

<a name="source-getting-started-install-config-type"></a>

The source install process supports the following installation types:
+ system-sandbox - (Default) Creates an isolated Python virtual environment, installs the AWS CLI into the virtual environment, and symlinks to the aws and aws_completer executable in the virtual environment. This install of the AWS CLI depends directly on the selected Python interpreter for its runtime.

  This is a lightweight install mechanism to get the AWS CLI installed on a system and follows best Python practices by sandboxing the installation in a virtual environment. This installation is intended for customers that want to install the AWS CLI from source in the most frictionless way possible with the installation coupled to your installation of Python.
+ portable-exe - Freezes the AWS CLI into a standalone executable that can be distributed to environments of similar architectures. This is the same process used to generate the official pre-built executables of the AWS CLI. The portable-exe freezes in a copy of the Python interpreter chosen in the configure step to use for the runtime of the AWS CLI. This allows it to be moved to other machines that may not have a Python interpreter.

  This type of builds is useful because you can ensure your AWS CLI installation isn't coupled to the environment's installed Python version and you can distribute a build to other system that may not already have Python installed. This enables you to control the dependencies and security on the AWS CLI executables you use.

To configure the installation type, use the --with-install-type option and specify a value of portable-exe or system-sandbox.

The following ./configure command example specifies a value of portable-exe:

#### [ Linux and macOS ]

```
$ ./configure {{--with-install-type=portable-exe}}
```

#### [ Windows PowerShell ]

```
PS C:\> C:\msys64\usr\bin\bash -lc "./configure {{--with-install-type=portable-exe}}"
```
