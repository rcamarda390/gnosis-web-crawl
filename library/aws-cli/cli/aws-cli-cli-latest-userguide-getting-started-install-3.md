---
title: "Installing or updating to the latest version of the AWS CLI: Linux (cont. 3)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Installing or updating to the latest version of the AWS CLI: Linux (cont. 3)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-install.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-install-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-install-4.md
---

# Installing or updating to the latest version of the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Installing or updating to the latest version of the AWS CLI: Linux (cont. 3).

## Linux (cont. 3)

   ```
   Key ID:           A6310ACC4672475C
   Type:             RSA
   Size:             4096/4096
   Created:          2019-09-18
   Expires:          2027-07-01
   User ID:          AWS CLI Team <aws-cli@amazon.com>
   Key fingerprint:  FB5D B77F D5C1 18B8 0511  ADA8 A631 0ACC 4672 475C
   ```

1. Import the AWS CLI public key with the following command, substituting {{public-key-file-name}} with the file name of the public key you created.

   ```
   $ gpg --import {{public-key-file-name}}
   gpg: /home/{{username}}/.gnupg/trustdb.gpg: trustdb created
   gpg: key A6310ACC4672475C: public key "AWS CLI Team <aws-cli@amazon.com>" imported
   gpg: Total number processed: 1
   gpg:               imported: 1
   ```

1. Download the install script and its signature file. The signature file has the same path and name as the script, but with the extension .sig.

   ```
   $ curl -fsSL https://awscli.amazonaws.com/v2/install.sh -o install.sh
   curl -fsSL https://awscli.amazonaws.com/v2/install.sh.sig -o install.sh.sig
   ```

1. Verify the signature, passing both the downloaded .sig and install.sh file names as parameters to the gpg command.

   ```
   $ gpg --verify install.sh.sig install.sh
   ```

   The output should look similar to the following.

## Linux (cont. 4)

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

#### [ Command line installer - Linux x86 (64-bit) ]

Follow these steps from the command line to install the AWS CLI on Linux. To update an installation created this way, see AWS CLI update instructions instead of repeating these steps.

The following are quick installation steps in a single copy and paste group that provide a basic installation. For guided instructions, see the steps that follow.

Note
(Optional) The following command block downloads and installs the AWS CLI without first verifying the integrity of your download. To verify the integrity of your download, use the below step by step instructions.

To install the AWS CLI, run the following commands.

```
$ curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
unzip awscliv2.zip
sudo ./aws/install
```

Guided installation steps
