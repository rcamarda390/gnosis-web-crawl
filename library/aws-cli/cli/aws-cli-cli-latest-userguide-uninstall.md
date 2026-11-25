---
title: "Uninstalling the AWS CLI version 2"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/uninstall.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Uninstalling the AWS CLI version 2."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-uninstall-2.md
---

# Uninstalling the AWS CLI version 2

> Source: https://docs.aws.amazon.com/cli/latest/userguide/uninstall.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Uninstalling the AWS CLI version 2.

This topic describes how to uninstall the AWS Command Line Interface version 2 (AWS CLI version 2).

AWS CLI version 2 uninstallation instructions:

## Linux

<a name="uninstall-linux"></a>

To uninstall, follow the same method you used to install the AWS CLI.

#### [ Command line installer ]

To uninstall the AWS CLI version 2, run the following commands.

1. Locate the symlink and install paths.
   + Use the which command to find the symlink. This shows the path you used with the --bin-dir parameter.

     ```
     $ which aws
     {{/usr/local/bin}}/aws
     ```
   + Use the ls command to find the directory that the symlink points to. This gives you the path you used with the --install-dir parameter.

     ```
     $ ls -l /usr/local/bin/aws
     lrwxrwxrwx 1 ec2-user ec2-user 49 Oct 22 09:49 /usr/local/bin/aws -> {{/usr/local/aws-cli}}/v2/current/bin/aws
     ```

1. Delete the two symlinks in the --bin-dir directory. If your user has write permission to these directories, you don't need to use sudo.

   ```
   $ sudo rm {{/usr/local/bin}}/aws
   $ sudo rm {{/usr/local/bin}}/aws_completer
   ```

1. Delete the --install-dir directory. If your user has write permission to this directory, you don't need to use sudo.

   ```
   $ sudo rm -rf {{/usr/local/aws-cli}}
   ```

1. (Optional) Remove the shared AWS SDK and AWS CLI settings information in the .aws folder.
Warning
These configuration and credentials settings are shared across all AWS SDKs and the AWS CLI. If you remove this folder, they cannot be accessed by any AWS SDKs that are still on your system.

   The default location of the .aws folder differs between platforms, by default the folder is located in {{\~/.aws/}}. If your user has write permission to this directory, you don't need to use sudo.

   ```
   $ sudo rm -rf {{~/.aws/}}
   ```

#### [ Snap ]

We provide an official AWS supported version of the AWS CLI on snap. If you used snap to install the AWS CLI, use the following steps:

1. Run the following snap remove command for the AWS CLI.

   ```
   $ snap remove aws-cli --classic
   ```

## Linux (cont. 1)

   If you used sudo to install the AWS CLI, you need to add it to the command.

   ```
   $ sudo snap remove aws-cli --classic
   ```

1. You might need to restart your command prompt window or your computer to remove all files.

1. (Optional) Remove the shared AWS SDK and AWS CLI settings information in the .aws folder.
Warning
These configuration and credentials settings are shared across all AWS SDKs and the AWS CLI. If you remove this folder, they cannot be accessed by any AWS SDKs that are still on your system.

   The default location of the .aws folder differs between platforms, by default the folder is located in {{\~/.aws/}}. If you have write permissions to this directory, you don't need to use sudo.

   ```
   $ sudo rm -r {{~/.aws/}}
   ```
