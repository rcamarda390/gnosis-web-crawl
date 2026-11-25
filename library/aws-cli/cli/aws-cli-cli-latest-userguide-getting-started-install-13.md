---
title: "Installing or updating to the latest version of the AWS CLI: macOS (cont. 8)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Installing or updating to the latest version of the AWS CLI: macOS (cont. 8)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-install.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-install-12.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-install-14.md
---

# Installing or updating to the latest version of the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Installing or updating to the latest version of the AWS CLI: macOS (cont. 8).

## macOS (cont. 8)

1. Because standard user permissions typically don't allow writing to folders in your $PATH, the installer in this mode doesn't try to add the symlinks to the aws and aws_completer programs. For the AWS CLI to run correctly, you must manually create the symlinks after the installer finishes. If your $PATH includes a folder you can write to and you specify the folder as the target's path, you can run the following command without sudo. If you don't have a writable folder in your $PATH, you must use sudo for permissions to write to the specified target folder. The default location for a symlink is /usr/local/bin/. Replace folder/installed with the path to your AWS CLI installation.

   ```
   $ sudo ln -s /{{folder/installed}}/aws-cli/aws /{{usr/local/bin}}/aws
   $ sudo ln -s /{{folder/installed}}/aws-cli/aws_completer /{{usr/local/bin}}/aws_completer
   ```

   After installation is complete, debug logs are written to /var/log/install.log.

1. To verify that the shell can find and run the aws command in your $PATH, use the following commands.

   ```
   $ which aws
   /usr/local/bin/aws
   $ aws --version
   aws-cli/2.27.41 Python/3.11.6 Darwin/23.3.0
   ```

   If the aws command cannot be found, you might need to restart your terminal or follow the troubleshooting in [Troubleshooting errors for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-troubleshooting.md).

## Windows

<a name="install-windows"></a>

#### Install requirements
<a name="install-windows-prereqs"></a>
+ We support the AWS CLI on Microsoft-supported versions of 64-bit Windows.
+ Admin rights to install software (if installing for all users).

#### Install the AWS CLI
<a name="install-windows-instructions"></a>

You can install the AWS CLI on Windows for all users (requires admin rights) or for only the current user (no admin rights required). The install script is the recommended method. We update the AWS CLI regularly; to see the latest version, see the [AWS CLI version 2 Changelog](https://raw.githubusercontent.com/aws/aws-cli/v2/CHANGELOG.rst) on *GitHub*. To update an existing installation, see AWS CLI update instructions.

#### [ Install script (recommended) ]

The install script downloads, verifies, and installs the AWS CLI for Windows in one step. It installs for the current user (%LOCALAPPDATA%\Programs\Amazon\AWSCLIV2) by default.

To install the AWS CLI, run the following command from a PowerShell prompt.

```
C:\> irm https://awscli.amazonaws.com/v2/install.ps1 | iex
```

To install for all users instead (installs under Program Files), which requires an elevated (Administrator) PowerShell prompt, download the script to a file first, then run it with the -System argument.

```
C:\> irm 'https://awscli.amazonaws.com/v2/install.ps1' -OutFile install.ps1; try { .\install.ps1 -System } finally { Remove-Item install.ps1 }
```

For the full list of options, run the script with -Help using the same pattern.

```
C:\> irm 'https://awscli.amazonaws.com/v2/install.ps1' -OutFile install.ps1; try { .\install.ps1 -Help } finally { Remove-Item install.ps1 }
```

(Optional) Verify the install script before running it

The install script is signed with an Authenticode signature that is embedded in the script. If you prefer to inspect and verify the script before running it, instead of piping it directly to iex, use the following steps.
