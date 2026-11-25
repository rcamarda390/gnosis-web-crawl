---
title: "Installing past releases of the AWS CLI version 2: Installation instructions (cont. 4)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-version.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Installing past releases of the AWS CLI version 2: Installation instructions (cont. 4)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-version.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-version-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-version-9.md
---

# Installing past releases of the AWS CLI version 2

> Source: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-version.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Installing past releases of the AWS CLI version 2: Installation instructions (cont. 4).

## Installation instructions (cont. 4)

1. Because standard user permissions typically don't allow writing to folders in your $PATH, the installer in this mode doesn't try to add the symlinks to the aws and aws_completer programs. For the AWS CLI to run correctly, you must manually create the symlinks after the installer finishes. If your $PATH includes a folder you can write to and you specify the folder as the target's path, you can run the following command without sudo. If you don't have a writable folder in your $PATH, you must use sudo for permissions to write to the specified target folder. The default location for a symlink is /usr/local/bin/.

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

<a name="versioned-windows"></a>

## Installation requirements

<a name="versioned-windows-reqs"></a>
+ You know which release of the AWS CLI version 2 you'd like to install. For a list of versions, see the [AWS CLI version 2 Changelog](https://raw.githubusercontent.com/aws/aws-cli/v2/CHANGELOG.rst) on *GitHub*.
+ We support the AWS CLI on Microsoft-supported versions of 64-bit Windows.
+ Admin rights to install software (if installing for all users).

## Installation instructions

<a name="versioned-windows-install"></a>

To update your current installation of AWS CLI version 2 on Windows, download a new installer each time you update to overwrite previous versions. AWS CLI is updated regularly. To see when the latest version was released, see the [AWS CLI version 2 Changelog](https://raw.githubusercontent.com/aws/aws-cli/v2/CHANGELOG.rst) on *GitHub*.

Note
The following instructions install the AWS CLI for all users, which requires admin rights. To install a specific version for only the current user without admin rights, use the AWSCLIV2-User.msi installer instead by appending a hyphen and the version number to the AWSCLIV2-User filename, for example AWSCLIV2-User-{{version.number}}.msi. The install commands and AWS CLI functionality are the same for both installers.

1. Download and run the AWS CLI MSI installer for Windows (64-bit) in one of the following ways:
   + Downloading and running the MSI installer: To create your download link for a specific version of the AWS CLI, append a hyphen and the version number to the filename.

     ```
     https://awscli.amazonaws.com/AWSCLIV2-{{version.number}}.msi
     ```

     For this example the filename for version {{2.0.30}} would be AWSCLIV2-2.0.30.msi resulting in the following link: [https://awscli.amazonaws.com/AWSCLIV2-2.0.30.msi](https://awscli.amazonaws.com/AWSCLIV2-2.0.30.msi).
   + Using the msiexec command: Alternatively, you can use the MSI installer by adding the link to the msiexec command. For a specific version of the AWS CLI, append a hyphen and the version number to the filename.

     ```
     C:\> msiexec.exe /i https://awscli.amazonaws.com/AWSCLIV2-{{version.number}}.msi
     ```

     For this example the filename for version {{2.0.30}} would be AWSCLIV2-2.0.30.msi resulting in the following link [https://awscli.amazonaws.com/AWSCLIV2-2.0.30.msi](https://awscli.amazonaws.com/AWSCLIV2-2.0.30.msi).
