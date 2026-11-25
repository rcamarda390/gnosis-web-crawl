---
title: "Building and installing the AWS CLI from source: Step 1: Setup all requirements (cont. 4)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-source-install.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Building and installing the AWS CLI from source: Step 1: Setup all requirements (cont. 4)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-source-install.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-source-install-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-source-install-6.md
---

# Building and installing the AWS CLI from source

> Source: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-source-install.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Building and installing the AWS CLI from source: Step 1: Setup all requirements (cont. 4).

## Step 1: Setup all requirements (cont. 4)

   Since Windows does not come with a POSIX-compliant shell, you need to install additional software to install the AWS CLI from source. [MSYS2](https://www.msys2.org/) provides a collection of tools and libraries to help build and install Windows software, especially for the POSIX-based scripting that Autotools uses.

   1. Install MSYS2. For information on installing and using MSYS2, see the [install and usage instructions](https://www.msys2.org/) in the *MSYS2 Documentation*.

   1. Open the MSYS2 terminal and install autotools using the following command.

      ```
      $ pacman -S autotools
      ```

Note
When using the configure, build, and install code examples in this guide for Windows, the default MSYS2 install path of C:\msys64\usr\bin\bash is assumed. When calling MSYS2 inside of PowerShell you'll be using the following format, with the bash command in quotes:

   ```
   PS C:\> C:\msys64\usr\bin\bash  -lc "{{command example}}"
   ```
The following command example calls the ./configure command.

   ```
   PS C:\> C:\msys64\usr\bin\bash  -lc "{{./configure}}"
   ```

1. A Python 3.8 or later interpreter is installed. The minimum Python version required follows the same timelines as the official[ Python support policy for AWS SDKs and Tools](https://aws.amazon.com/blogs/developer/python-support-policy-updates-for-aws-sdks-and-tools/). An interpreter is only supported 6 months after its end-of-support date.

1. (Optional) Install all build and runtime Python library dependencies of the AWS CLI. The ./configure command informs you if you are missing any dependencies and how to install them.

   You can automatically install and use these dependencies through configuration, see Downloading dependencies for more information.

## Step 2: Configuring the AWS CLI source installation

<a name="source-getting-started-install-config"></a>

Configuration for building and installing the AWS CLI is specified using the configure script. For the documentation of all configuration options, run the configure script with the --help option:

#### [ Linux and macOS ]

```
$ ./configure --help
```

#### [ Windows PowerShell ]

```
PS C:\> C:\msys64\usr\bin\bash -lc "./configure --help"
```

Topics
+ Install location
+ Python interpreter
+ Downloading dependencies
+ Install type
