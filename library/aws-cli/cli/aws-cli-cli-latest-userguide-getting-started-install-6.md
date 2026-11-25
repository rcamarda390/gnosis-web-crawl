---
title: "Installing or updating to the latest version of the AWS CLI: Linux (cont. 9)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Installing or updating to the latest version of the AWS CLI: Linux (cont. 9)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-install.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-install-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-install-7.md
---

# Installing or updating to the latest version of the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Installing or updating to the latest version of the AWS CLI: Linux (cont. 9).

## Linux (cont. 9)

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

#### [ Command line - Linux ARM ]

Follow these steps from the command line to install the AWS CLI on Linux. To update an installation created this way, see AWS CLI update instructions instead of repeating these steps.

The following are quick installation steps in a single copy and paste group that provide a basic installation. For guided instructions, see the steps that follow.

## Linux (cont. 10)

Note
(Optional) The following command block downloads and installs the AWS CLI without first verifying the integrity of your download. To verify the integrity of your download, use the below step by step instructions.

To install the AWS CLI, run the following commands.

```
$ curl "https://awscli.amazonaws.com/awscli-exe-linux-aarch64.zip" -o "awscliv2.zip"
unzip awscliv2.zip
sudo ./aws/install
```

Guided installation steps

1. Download the installation file in one of the following ways:
   + Use the curl command – The -o option specifies the file name that the downloaded package is written to. The options on the following example command write the downloaded file to the current directory with the local name awscliv2.zip.

     ```
     $ curl "https://awscli.amazonaws.com/awscli-exe-linux-aarch64.zip" -o "awscliv2.zip"
     ```
   + Downloading from the URL – To download the installer with your browser, use the following URL: [https://awscli.amazonaws.com/awscli-exe-linux-aarch64.zip](https://awscli.amazonaws.com/awscli-exe-linux-aarch64.zip)

1. (Optional) Verifying the integrity of your downloaded zip file

   If you chose to manually download the AWS CLI installer package .zip in the above steps, you can use the following steps to verify the signatures by using the GnuPG tool.

   The AWS CLI installer package .zip files are cryptographically signed using PGP signatures. If there is any damage or alteration of the files, this verification fails and you should not proceed with installation.

   1. Download and install the gpg command using your package manager. For more information about GnuPG, see the [GnuPG website](https://www.gnupg.org/).

   1. To create the public key file, create a text file and paste in the following text.
