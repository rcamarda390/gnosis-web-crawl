---
title: "Installing or updating to the latest version of the AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Installing or updating to the latest version of the AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-install-2.md
---

# Installing or updating to the latest version of the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Installing or updating to the latest version of the AWS CLI.

This topic describes how to install or update the latest release of the AWS Command Line Interface (AWS CLI) on supported operating systems. For information on the latest releases of AWS CLI, see the [AWS CLI version 2 Changelog](https://raw.githubusercontent.com/aws/aws-cli/v2/CHANGELOG.rst) on GitHub.

To install a past release of the AWS CLI, see [Installing past releases of the AWS CLI version 2](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-version.md). For uninstall instructions, see [Uninstalling the AWS CLI version 2](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-uninstall.md).

Important
AWS CLI versions 1 and 2 use the same aws command name. If you previously installed AWS CLI version 1, see [Migration guide for the AWS CLI version 2](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration.md).

Topics
+ AWS CLI install instructions
+ AWS CLI update instructions
+ Troubleshooting AWS CLI install and uninstall errors
+ Next steps

## AWS CLI install instructions

<a name="getting-started-install-instructions"></a>

For installation instructions, expand the section for your operating system.

## Linux

<a name="install-linux"></a>

#### Install requirements
<a name="install-linux-prereqs"></a>
+ You must be able to extract or "unzip" the downloaded package. If your operating system doesn't have the built-in unzip command, use an equivalent.
+ The AWS CLI uses glibc, groff, and less. These are included by default in most major distributions of Linux.
+ We support the AWS CLI on 64-bit versions of recent distributions of CentOS, Fedora, Ubuntu, Amazon Linux 1, Amazon Linux 2, Amazon Linux 2023, and Linux ARM.
+ Because AWS doesn't maintain third-party repositories other than snap, we can’t guarantee that they contain the latest version of the AWS CLI.

#### Install the AWS CLI
<a name="install-linux-instructions"></a>

Warning
If this is your first time updating on Amazon Linux, to install the latest version of the AWS CLI, you must uninstall the pre-installed yum version using the following command:

```
$ sudo yum remove awscli
```
After the yum installation of the AWS CLI is removed, follow the below Linux install instructions.

You can install the AWS CLI by using one of the following methods:
+ The install script is the recommended way to install the AWS CLI. To update the AWS CLI, see AWS CLI update instructions.
+ The command line installer is a good option for version control because you can specify the version to install. This option does not auto-update; to update, see AWS CLI update instructions.
+ The officially supported snap package is a good option to always have the latest version of the AWS CLI as snap packages automatically refresh. There is no built-in support for selecting minor versions of AWS CLI and therefore is not an optimal install method if your team needs to pin versions.

#### [ Install script (recommended) ]

The install script downloads, verifies, and installs the AWS CLI for Linux in one step. It works for both Linux x86 (64-bit) and Linux ARM, and installs for the current user by default.
