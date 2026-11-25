---
title: "Installing or updating to the latest version of the AWS CLI: Linux (cont. 15)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Installing or updating to the latest version of the AWS CLI: Linux (cont. 15)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-install.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-install-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-install-10.md
---

# Installing or updating to the latest version of the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Installing or updating to the latest version of the AWS CLI: Linux (cont. 15).

## Linux (cont. 15)

1. If your Linux platform does not already have snap installed, install snap on your platform.

   1. For information on installing snap, see [Installing the daemon](https://snapcraft.io/docs/installing-snapd) in the *Snap documentation*.

   1. You may need to restart your system so that your PATH variables are updated correctly. If you are having installation issues, follow steps in [Fix common issues](https://snapcraft.io/docs/fix-common-issues) in the *Snap documentation*.

   1. To verify that snap is installed correctly, run the following command.

      ```
      $ snap version
      ```

1. Run the following snap install command for the AWS CLI.

   ```
   $ snap install aws-cli --classic
   ```

   Depending on your permissions, you may need to add sudo to the command.

   ```
   $ sudo snap install aws-cli --classic
   ```
Note
To view the snap repository for the AWS CLI, including additional snap instructions, see the [aws-cli](https://snapcraft.io/aws-cli) page in the *Canonical Snapcraft website*.

1. Verify that the AWS CLI installed correctly.

   ```
   $ aws --version
   aws-cli/2.27.41 Python/3.11.6 Linux/5.10.205-195.807.amzn2.x86_64
   ```

   If you get an error, see [Troubleshooting errors for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-troubleshooting.md).

## macOS

<a name="install-macos"></a>

#### Install requirements
<a name="install-macos-prereqs"></a>
+ We support the AWS CLI on macOS versions 11 and later. For more information, see [macOS support policy updates for the AWS CLI v2](https://aws.amazon.com/blogs/developer/macos-support-policy-updates-for-the-aws-cli-v2/) on the *AWS Developer Tools Blog*.
+ Because AWS doesn't maintain third-party repositories, we can’t guarantee that they contain the latest version of the AWS CLI.

macOS version support matrix

| AWS CLI version | Supported macOS version |
| --- | --- |
| 2.21.0 – current | 11\+ |
| 2.17.0 –2.20.0 | 10.15\+ |
| 2.0.0 – 2.16.12 | 10.14 and below |

#### Install the AWS CLI
<a name="install-macos0-instructions"></a>

You can install the AWS CLI on macOS in the following ways. The install script is the recommended method. To update an existing installation, see AWS CLI update instructions.

#### [ Install script (recommended) ]

The install script downloads, verifies, and installs the AWS CLI for macOS in one step. It installs for the current user by default.

To install the AWS CLI, run the following command.

```
$ curl -fsSL https://awscli.amazonaws.com/v2/install.sh | bash
```

Note
By default, the script installs to $HOME/.local/share/aws-cli and creates a symlink in $HOME/.local/bin. To install to different locations, set the $XDG_DATA_HOME and $XDG_BIN_HOME environment variables before running the script.

To install for all users instead (installs to /usr/local/aws-cli and /usr/local/bin), which requires sudo, pass the --system argument to the script.

```
$ curl -fsSL https://awscli.amazonaws.com/v2/install.sh | sudo bash -s -- --system
```

For the full list of options, run the script with --help.

```
$ curl -fsSL https://awscli.amazonaws.com/v2/install.sh | bash -s -- --help
```

(Optional) Verify the install script before running it

## macOS (cont. 1)

The install script is cryptographically signed using a PGP signature. If you prefer to inspect and verify the script before running it, instead of piping it directly to bash, use the following steps. If there is any damage or alteration of the script, this verification fails and you should not run it.

1. Install the gpg command. macOS doesn't include gpg by default, so install it with a package manager such as [Homebrew](https://brew.sh/). For more information about GnuPG, see the [GnuPG website](https://www.gnupg.org/).

   ```
   $ brew install gnupg
   ```

1. To create the public key file, create a text file and paste in the following text.
