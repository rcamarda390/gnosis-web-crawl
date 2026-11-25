---
title: "Installing past releases of the AWS CLI version 2"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-version.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Installing past releases of the AWS CLI version 2."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-version-2.md
---

# Installing past releases of the AWS CLI version 2

> Source: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-version.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Installing past releases of the AWS CLI version 2.

This topic describes how to install the past releases of the AWS Command Line Interface version 2 (AWS CLI) on supported operating systems. For information on the AWS CLI version 2 releases, see the [AWS CLI version 2 Changelog](https://raw.githubusercontent.com/aws/aws-cli/v2/CHANGELOG.rst) on GitHub.

AWS CLI version 2 installation instructions:

## Linux

<a name="versioned-linux"></a>

## Installation requirements

<a name="versioned-linux-reqs"></a>
+ You know which release of the AWS CLI version 2 you'd like to install. For a list of versions, see the [AWS CLI version 2 Changelog](https://raw.githubusercontent.com/aws/aws-cli/v2/CHANGELOG.rst) on *GitHub*.
+ You must be able to extract or "unzip" the downloaded package. If your operating system doesn't have the built-in unzip command, use an equivalent.
+ The AWS CLI version 2 uses glibc, groff, and less. These are included by default in most major distributions of Linux.
+ We support the AWS CLI version 2 on 64-bit versions of recent distributions of CentOS, Fedora, Ubuntu, Amazon Linux 1, Amazon Linux 2 and Linux ARM.
+ Because AWS doesn't maintain third-party repositories, we can’t guarantee that they contain the latest version of the AWS CLI.

## Installation instructions

<a name="versioned-linux-instructions"></a>

Follow these steps from the command line to install the AWS CLI on Linux.

We provide the steps in one easy to copy and paste group based on whether you use 64-bit Linux or Linux ARM. See the descriptions of each line in the steps that follow.

#### [ Linux x86 (64-bit) ]

Note
(Optional) The following command block downloads and installs the AWS CLI without first verifying the integrity of your download. To verify the integrity of your download, use the below step by step instructions.

 For a list of versions, see the [AWS CLI version 2 Changelog](https://raw.githubusercontent.com/aws/aws-cli/v2/CHANGELOG.rst) on *GitHub*.

To install the AWS CLI, run the following commands.

To specify a version, append a hyphen and the version number to the filename. For this example the filename for version {{2.0.30}} would be awscli-exe-linux-x86_64-2.0.30.zip resulting in the following command:

```
$ curl "https://awscli.amazonaws.com/{{awscli-exe-linux-x86_64-2.0.30.zip}}" -o "awscliv2.zip"
unzip awscliv2.zip
sudo ./aws/install
```

To update your current installation of the AWS CLI, add your existing symlink and installer information to construct the install command using the --bin-dir, --install-dir, and --update parameters. The following command block uses an example symlink of {{/usr/local/bin}} and example installer location of {{/usr/local/aws-cli}}.

```
$ curl "https://awscli.amazonaws.com/{{awscli-exe-linux-x86_64-2.0.30.zip}}" -o "awscliv2.zip"
unzip awscliv2.zip
sudo ./aws/install --bin-dir {{/usr/local/bin}} --install-dir {{/usr/local/aws-cli}} --update
```

#### [ Linux ARM ]

Note
(Optional) The following command block downloads and installs the AWS CLI without first verifying the integrity of your download. To verify the integrity of your download, use the below step by step instructions.
