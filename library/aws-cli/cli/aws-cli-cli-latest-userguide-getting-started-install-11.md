---
title: "Installing or updating to the latest version of the AWS CLI: macOS (cont. 4)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Installing or updating to the latest version of the AWS CLI: macOS (cont. 4)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-install.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-install-10.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-install-12.md
---

# Installing or updating to the latest version of the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Installing or updating to the latest version of the AWS CLI: macOS (cont. 4).

## macOS (cont. 4)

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

1. After the signature is verified, run the local copy of the script. To install for the current user, run the following command.

   ```
   $ bash install.sh
   ```

   To install for all users instead, which requires sudo, pass the --system argument.

   ```
   $ sudo bash install.sh --system
   ```

To update the AWS CLI, see AWS CLI update instructions.

#### [ GUI installer ]

The following steps show how to install the latest version of the AWS CLI by using the standard macOS user interface and your browser.

1. In your browser, download the macOS pkg file: [https://awscli.amazonaws.com/AWSCLIV2.pkg](https://awscli.amazonaws.com/AWSCLIV2.pkg)

## macOS (cont. 5)

1. Run your downloaded file and follow the on-screen instructions. You can choose to install the AWS CLI in the following ways:
   + For all users on the computer (requires sudo)
     + You can install to any folder, or choose the recommended default folder of /usr/local/aws-cli.
     + The installer automatically creates a symlink at /usr/local/bin/aws that links to the main program in the installation folder you chose.
   + For only the current user (doesn't require sudo)
     + You can install to any folder to which you have write permission.
     + Due to standard user permissions, after the installer finishes, you must manually create a symlink file in your $PATH that points to the aws and aws_completer programs by using the following commands at the command prompt. The default location for a symlink is /usr/local/bin/:

       ```
       $ ln -s /{{folder/installed}}/aws-cli/aws /{{usr/local/bin}}/aws
       $ ln -s /{{folder/installed}}/aws-cli/aws_completer /{{usr/local/bin}}/aws_completer
       ```

        If you don't have write permissions to the folder, you may need to use sudo in your command. The following example uses sudo with the default location for a symlink in /usr/local/bin/:

       ```
       $ sudo ln -s /{{folder/installed}}/aws-cli/aws /{{usr/local/bin}}/aws
       $ sudo ln -s /{{folder/installed}}/aws-cli/aws_completer /{{usr/local/bin}}/aws_completer
       ```
Note
You can view debug logs for the installation by pressing Cmd\+L anywhere in the installer. This opens a log pane that enables you to filter and save the log. The log file is also automatically saved to /var/log/install.log.

1. To verify that the shell can find and run the aws command in your $PATH, use the following commands.

   ```
   $ which aws
   /usr/local/bin/aws
   $ aws --version
   aws-cli/2.27.41 Python/3.11.6 Darwin/23.3.0
   ```
