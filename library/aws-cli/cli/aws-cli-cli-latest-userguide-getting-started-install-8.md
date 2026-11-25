---
title: "Installing or updating to the latest version of the AWS CLI: Linux (cont. 13)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Installing or updating to the latest version of the AWS CLI: Linux (cont. 13)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-install.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-install-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-install-9.md
---

# Installing or updating to the latest version of the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Installing or updating to the latest version of the AWS CLI: Linux (cont. 13).

## Linux (cont. 13)

      ```
      gpg: Signature made Mon Nov  4 19:00:01 2019 PST
      gpg:                using RSA key FB5D B77F D5C1 18B8 0511 ADA8 A631 0ACC 4672 475C
      gpg: Good signature from "AWS CLI Team <aws-cli@amazon.com>" [unknown]
      gpg: WARNING: This key is not certified with a trusted signature!
      gpg:          There is no indication that the signature belongs to the owner.
      Primary key fingerprint: FB5D B77F D5C1 18B8 0511  ADA8 A631 0ACC 4672 475C
      ```
Important
The warning in the output is expected and doesn't indicate a problem. It occurs because there isn't a chain of trust between your personal PGP key (if you have one) and the AWS CLI PGP key. For more information, see [Web of trust](https://en.wikipedia.org/wiki/Web_of_trust).

1. Unzip the installer. If your Linux distribution doesn't have a built-in unzip command, use an equivalent to unzip it. The following example command unzips the package and creates a directory named aws under the current directory.

   ```
   $ unzip awscliv2.zip
   ```
Note
When updating from a previous version, the unzip command prompts to overwrite existing files. To skip these prompts, such as with script automation, use the -u update flag for unzip. This flag automatically updates existing files and creates new ones as needed.

   ```
   $ unzip -u awscliv2.zip
   ```

1. Run the install program. The installation command uses a file named install in the newly unzipped aws directory. By default, the files are all installed to /usr/local/aws-cli, and a symbolic link is created in /usr/local/bin. The command includes sudo to grant write permissions to those directories.

   ```
   $ sudo ./aws/install
   ```

## Linux (cont. 14)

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
To update an installation created this way, see AWS CLI update instructions.

1. Confirm the installation with the following command.

   ```
   $ aws --version
   aws-cli/2.27.41 Python/3.11.6 Linux/5.10.205-195.807.amzn2.x86_64
   ```

   If the aws command cannot be found, you might need to restart your terminal or follow the troubleshooting in [Troubleshooting errors for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-troubleshooting.md).

#### [ Snap package ]

We provide an official AWS supported version of the AWS CLI on snap. If you want to always have the latest version of the AWS CLI installed on your system, a snap package provides this for you as it auto-updates. There is no built-in support for selecting minor versions of AWS CLI and therefore it is not an optimal install method if your team needs to pin versions. If you want to install a specific minor version of the AWS CLI, we suggest you use the command line installer.
