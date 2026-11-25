---
title: "Building and installing the AWS CLI from source: Step 5: Verifying the AWS CLI installation"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-source-install.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Building and installing the AWS CLI from source: Step 5: Verifying the AWS CLI installation."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-source-install.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-source-install-9.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-source-install-11.md
---

# Building and installing the AWS CLI from source

> Source: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-source-install.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Building and installing the AWS CLI from source: Step 5: Verifying the AWS CLI installation.

## Step 5: Verifying the AWS CLI installation

<a name="source-getting-started-install-verify"></a>

Confirm the AWS CLI successfully installed by using the following command:

```
$ aws --version
aws-cli/2.27.41 Python/3.11.6 Windows/10 exe/AMD64 prompt/off
```

If the aws command is not recognized, you may need to restart your terminal for new symlinks to update. If you come across additional issues after installing or uninstalling the AWS CLI, see [Troubleshooting errors for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-troubleshooting.md) for common troubleshooting steps

## Workflow examples

<a name="source-getting-started-install-workflows"></a>

This section provides some basic workflow examples for installing from source.

## Basic Linux and macOS install

<a name="source-getting-started-install-workflows-basic"></a>

The following example is a basic installation workflow where the AWS CLI is installed in the default location of /usr/local/lib/aws-cli.

```
$ cd {{path/to/cli/respository/}}
$ ./configure
$ make
$ make install
```

## Automated Windows install

<a name="source-getting-started-install-workflows-win"></a>

Note
You must run PowerShell as an Administrator to use this workflow.

MSYS2 can be used in an automated fashion in a CI setting, see [Using MSYS2 in CI](https://www.msys2.org/docs/ci/) in the *MSYS2 Documentation*.

#### [ Downloaded Tarball ]

Download the awscli.tar.gz file, extract, and install the AWS CLI. When using the following commands, replace the following paths:
+ C:\msys64\usr\bin\bash with the location of your MSYS2 path.
+ .\awscli-2.x.x\ with the extracted awscli.tar.gz folder name.
+ PYTHON='C:\path\to\python.exe' with your local Python path.

The following code example automates building and installing the AWS CLI from PowerShell using MSYS2, and specifies which local install of Python to use:

```
PS C:\> curl "https://awscli.amazonaws.com/awscli.tar.gz" -o "awscliv2.zip"  #  Download the awscli.tar.gz file in the current working directory
PS C:\> tar -xvzf .\awscli.tar.gz #  Extract awscli.tar.gz file
PS C:\> cd {{.\awscli-2.x.x\}} #  Navigate to the root of the extracted files
PS C:\> $env:CHERE_INVOKING = 'yes' #  Preserve the current working directory
PS C:\> {{C:\msys64\usr\bin\bash}}  -lc " PYTHON='{{C:\path\to}}\python.exe' ./configure --prefix='C:\Program Files\AWSCLI' --with-download-deps "
PS C:\> C:\msys64\usr\bin\bash  -lc "make"
PS C:\> C:\msys64\usr\bin\bash  -lc "make install"
PS C:\> $Env:PATH +=";C:\Program Files\AWSCLI\bin\"
PS C:\> aws --version
aws-cli/2.27.41 Python/3.11.6 Windows/10 source-sandbox/AMD64
```

#### [ GitHub Repository ]

## Automated Windows install (cont. 1)

Download the awscli.tar.gz file, extract, and install the AWS CLI. When using the following commands, replace the following paths:
+ C:\msys64\usr\bin\bash with the location of your MSYS2 path.
+ C:path\to\cli\repository\ with the path to your cloned [AWS CLI repository](https://github.com/aws/aws-cli) from *GitHub*. For more information, see [Fork a repo](https://docs.github.com/en/get-started/quickstart/fork-a-repo) in the *GitHub Docs*
+ PYTHON='C:\path\to\python.exe' with your local Python path.

The following code example automates building and installing the AWS CLI from PowerShell using MSYS2, and specifies which local install of Python to use:

```
PS C:\> cd {{C:path\to\cli\repository\}}
PS C:\> $env:CHERE_INVOKING = 'yes' #  Preserve the current working directory
PS C:\> {{C:\msys64\usr\bin\bash}}  -lc " PYTHON='{{C:\path\to}}\python.exe' ./configure --prefix='C:\Program Files\AWSCLI' --with-download-deps "
PS C:\> C:\msys64\usr\bin\bash  -lc "make"
PS C:\> C:\msys64\usr\bin\bash  -lc "make install"
PS C:\> $Env:PATH +=";C:\Program Files\AWSCLI\bin\"
PS C:\> aws --version
```
