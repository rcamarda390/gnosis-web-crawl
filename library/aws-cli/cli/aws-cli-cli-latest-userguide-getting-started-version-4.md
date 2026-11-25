---
title: "Installing past releases of the AWS CLI version 2: Installation instructions (cont. 5)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-version.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Installing past releases of the AWS CLI version 2: Installation instructions (cont. 5)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-version.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-version-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-version-5.md
---

# Installing past releases of the AWS CLI version 2

> Source: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-version.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Installing past releases of the AWS CLI version 2: Installation instructions (cont. 5).

## Installation instructions (cont. 5)

      ```
      Key ID:           A6310ACC4672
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

   1. Download the AWS CLI signature file for the package you downloaded. It has the same path and name as the .zip file it corresponds to, but has the extension .sig. In the following examples, we save it to the current directory as a file named awscliv2.sig.

#### [ Linux x86 (64-bit) ]

      For the latest version of the AWS CLI, use the following command block:

      ```
      $ curl -o awscliv2.sig https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip.sig
      ```

      For a specific version of the AWS CLI, append a hyphen and the version number to the filename. For this example the filename for version {{2.0.30}} would be awscli-exe-linux-x86_64-2.0.30.zip.sig resulting in the following command:

      ```
      $ curl -o awscliv2.sig https://awscli.amazonaws.com/{{awscli-exe-linux-x86_64-2.0.30.zip.sig}}
      ```

       For a list of versions, see the [AWS CLI version 2 Changelog](https://raw.githubusercontent.com/aws/aws-cli/v2/CHANGELOG.rst) on *GitHub*.

#### [ Linux ARM ]

      For the latest version of the AWS CLI, use the following command block:

      ```
      $ curl -o awscliv2.sig https://awscli.amazonaws.com/awscli-exe-linux-aarch64.zip.sig
      ```

## Installation instructions (cont. 6)

      For a specific version of the AWS CLI, append a hyphen and the version number to the filename. For this example the filename for version {{2.0.30}} would be awscli-exe-linux-aarch64-2.0.30.zip.sig resulting in the following command:

      ```
      $ curl -o awscliv2.sig https://awscli.amazonaws.com/{{awscli-exe-linux-aarch64-2.0.30.zip.sig}}
      ```

       For a list of versions, see the [AWS CLI version 2 Changelog](https://github.com/aws/aws-cli/blob/v2/CHANGELOG.rst?plain=1) on *GitHub*.

   1. Verify the signature, passing both the downloaded .sig and .zip file names as parameters to the gpg command.

      ```
      $ gpg --verify awscliv2.sig awscliv2.zip
      ```

      The output should look similar to the following.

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
