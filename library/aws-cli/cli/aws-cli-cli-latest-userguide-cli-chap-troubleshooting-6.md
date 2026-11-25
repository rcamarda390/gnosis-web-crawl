---
title: "Troubleshooting errors for the AWS CLI: The \"aws --version\" command returns a different version than you installed"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Troubleshooting errors for the AWS CLI: The \"aws --version\" command returns a different version than you installed."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-troubleshooting.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-troubleshooting-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-troubleshooting-7.md
---

# Troubleshooting errors for the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-troubleshooting.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting errors for the AWS CLI: The "aws --version" command returns a different version than you installed.

## The "aws --version" command returns a different version than you installed

<a name="tshoot-install-wrong-version"></a>

Your terminal might be returning a different PATH for the AWS CLI than you expect.

Possible cause: The terminal needs to be restarted after installing
If the aws command shows the wrong version, you might need to restart your terminal for it to recognize any PATH updates. All open terminals needs to be closed, not just your active terminal.
Back to top

Possible cause: The system needs to be restarted after installing
If the aws command shows the wrong version and restarting the terminal didn't work, you might need to restart your system for it to recognize your PATH updates.
Back to top

Possible cause: You have multiple versions of the AWS CLI
If you updated the AWS CLI and used a different install method than your pre-existing installation, it might cause multiple versions to be installed. For example, if on Linux or macOS you used pip for your current install, but tried to update using the .pkg install file, this could cause some conflicts especially with your PATH pointing to the old version.
To resolve this, uninstall all versions of the AWS CLI and perform a clean install.
After uninstalling all versions, follow instructions appropriate for your operating system to install your desired version of the [AWS CLI version 1](https://docs.aws.amazon.com/cli/v1/userguide/cli-chap-install.html) or [AWS CLI version 2](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-install.md).
If this is happening after you installed the AWS CLI version 2 with a pre-existing install of AWS CLI version 1, follow the migration instructions in  [Installing AWS CLI version 2 from AWS CLI version 1](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-instructions.md).
Back to top

## The "aws --version" command returns a version after uninstalling the AWS CLI

<a name="tshoot-uninstall-1"></a>

This often occurs when there is still an AWS CLI installed somewhere on your system.

Possible cause: The terminal needs to be restarted after uninstalling
If the aws --version command still works, you might need to restart your terminal for it to recognize any terminal updates.
Back to top

Possible cause: You have multiple versions of the AWS CLI on your system, or didn't use the same uninstall method that you used to originally install the AWS CLI
The AWS CLI might not uninstall correctly if you uninstalled the AWS CLI using a different method than you used to install it, or if you installed multiple versions. For example, if you used pip for your current install, you must use pip to uninstall it. To resolve this, uninstall AWS CLI using the same method that you used to install it.

1. Follow the instructions appropriate for your operating system and your original installation method to uninstall the [AWS CLI version 1](https://docs.aws.amazon.com/cli/v1/userguide/cli-chap-install.html) and [AWS CLI version 2](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-uninstall.md).

1. Close all terminals you have open.

1. Open your preferred terminal, enter in the following command and confirm that no version is returned.

   ```
   $ aws --version
   command not found: aws
   ```
