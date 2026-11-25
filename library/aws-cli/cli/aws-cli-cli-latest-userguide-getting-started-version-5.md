---
title: "Installing past releases of the AWS CLI version 2: Installation instructions (cont. 7)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-version.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Installing past releases of the AWS CLI version 2: Installation instructions (cont. 7)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-version.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-version-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-version-6.md
---

# Installing past releases of the AWS CLI version 2

> Source: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-version.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Installing past releases of the AWS CLI version 2: Installation instructions (cont. 7).

## Installation instructions (cont. 7)

1. Run the install program. The installation command uses a file named install in the newly unzipped aws directory. By default, the files are all installed to /usr/local/aws-cli, and a symbolic link is created in /usr/local/bin. The command includes sudo to grant write permissions to those directories.

   ```
   $ sudo ./aws/install
   ```

   You can install without sudo if you specify directories that you already have write permissions to. Use the following instructions for the install command to specify the installation location:
   + Ensure that the paths you provide to the -i and -b parameters contain no volume name or directory names that contain any space characters or other white space characters. If there is a space, the installation fails.
   + --install-dir or -i – This option specifies the directory to copy all of the files to.

     The default value is /usr/local/aws-cli.
   + --bin-dir or -b – This option specifies that the main aws program in the install directory is symbolically linked to the file aws in the specified path. You must have write permissions to the specified directory. Creating a symlink to a directory that is already in your path eliminates the need to add the install directory to the user's $PATH variable.

     The default value is /usr/local/bin.

   ```
   $ ./aws/install -i {{/usr/local/aws-cli}} -b {{/usr/local/bin}}
   ```
Note
To update your current installation of the AWS CLI version 2 to a newer version, add your existing symlink and installer information to construct the install command with the --update parameter.

   ```
   $ sudo ./aws/install --bin-dir {{/usr/local/bin}} --install-dir {{/usr/local/aws-cli}} --update
   ```
To locate the existing symlink and installation directory, use the following steps:
Use the which command to find your symlink. This gives you the path to use with the --bin-dir parameter.

## Installation instructions (cont. 8)

      ```
      $ which aws
      {{/usr/local/bin}}/aws
      ```
Use the ls command to find the directory that your symlink points to. This gives you the path to use with the --install-dir parameter.

      ```
      $ ls -l /usr/local/bin/aws
      lrwxrwxrwx 1 ec2-user ec2-user 49 Oct 22 09:49 /usr/local/bin/aws -> {{/usr/local/aws-cli}}/v2/current/bin/aws
      ```

1. Confirm the installation with the following command.

   ```
   $ aws --version
   aws-cli/2.27.41 Python/3.11.6 Linux/5.10.205-195.807.amzn2.x86_64
   ```

   If the aws command cannot be found, you might need to restart your terminal or follow the troubleshooting in [Troubleshooting errors for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-troubleshooting.md).

## macOS

<a name="versioned-macos"></a>

## Installation requirements

<a name="versioned-macos-reqs"></a>
+ You know which release of the AWS CLI version 2 you'd like to install. For a list of versions, see the [AWS CLI version 2 Changelog](https://github.com/aws/aws-cli/blob/v2/CHANGELOG.rst?plain=1) on *GitHub*.
+ We support the AWS CLI version 2 on Apple-supported versions of 64-bit macOS.
+ Because AWS doesn't maintain third-party repositories, we can’t guarantee that they contain the latest version of the AWS CLI.
