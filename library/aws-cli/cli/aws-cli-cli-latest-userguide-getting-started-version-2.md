---
title: "Installing past releases of the AWS CLI version 2: Installation instructions (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-version.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Installing past releases of the AWS CLI version 2: Installation instructions (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-version.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-version-3.md
---

# Installing past releases of the AWS CLI version 2

> Source: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-version.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Installing past releases of the AWS CLI version 2: Installation instructions (cont. 1).

## Installation instructions (cont. 1)

 For a list of versions, see the [AWS CLI version 2 Changelog](https://raw.githubusercontent.com/aws/aws-cli/v2/CHANGELOG.rst) on *GitHub*.

To install the AWS CLI, run the following commands.

To specify a version, append a hyphen and the version number to the filename. For this example the filename for version {{2.0.30}} would be awscli-exe-linux-aarch64-2.0.30.zip resulting in the following command:

```
$ curl "https://awscli.amazonaws.com/{{awscli-exe-linux-aarch64-2.0.30.zip}}" -o "awscliv2.zip"
unzip awscliv2.zip
sudo ./aws/install
```

To update your current installation of the AWS CLI, add your existing symlink and installer information to construct the install command using the --bin-dir, --install-dir, and --update parameters. The following command block uses an example symlink of {{/usr/local/bin}} and example installer location of {{/usr/local/aws-cli}}.

```
$ curl "https://awscli.amazonaws.com/{{awscli-exe-linux-aarch64-2.0.30.zip}}" -o "awscliv2.zip"
unzip awscliv2.zip
sudo ./aws/install --bin-dir {{/usr/local/bin}} --install-dir {{/usr/local/aws-cli}} --update
```

1. Download the installation file in one of the following ways:

#### [ Linux x86 (64-bit) ]
   + Use the curl command – The -o option specifies the file name that the downloaded package is written to. The options on the following example command write the downloaded file to the current directory with the local name awscliv2.zip.

     To specify a version, append a hyphen and the version number to the filename. For this example the filename for version {{2.0.30}} would be awscli-exe-linux-x86_64-2.0.30.zip resulting in the following command:

     ```
     $ curl "https://awscli.amazonaws.com/{{awscli-exe-linux-x86_64-2.0.30.zip}}" -o "awscliv2.zip"
     ```

      For a list of versions, see the [AWS CLI version 2 Changelog](https://raw.githubusercontent.com/aws/aws-cli/v2/CHANGELOG.rst) on *GitHub*.
   + Downloading from the URL –

## Installation instructions (cont. 2)

     In your browser, download your specific version of the AWS CLI by appending a hyphen and the version number to the filename.

     ```
     https://awscli.amazonaws.com/awscli-exe-linux-x86_64-{{version.number}}.zip
     ```

     For this example the filename for version {{2.0.30}} would be awscli-exe-linux-x86\_64-2.0.30.zip resulting in the following link: [https://awscli.amazonaws.com/awscli-exe-linux-x86_64-2.0.30.zip](https://awscli.amazonaws.com/awscli-exe-linux-x86_64-2.0.30.zip)

#### [ Linux ARM ]
   + Use the curl command – The -o option specifies the file name that the downloaded package is written to. The options on the following example command write the downloaded file to the current directory with the local name awscliv2.zip.

     To specify a version, append a hyphen and the version number to the filename. For this example the filename for version {{2.0.30}} would be awscli-exe-linux-aarch64-2.0.30.zip resulting in the following command:

     ```
     $ curl "https://awscli.amazonaws.com/{{awscli-exe-linux-aarch64-2.0.30.zip}}" -o "awscliv2.zip"
     unzip awscliv2.zip
     sudo ./aws/install
     ```
   + Downloading from the URL –

     In your browser, download your specific version of the AWS CLI by appending a hyphen and the version number to the filename.

     ```
     https://awscli.amazonaws.com/awscli-exe-linux-aarch64-{{version.number}}.zip
     ```

     For this example the filename for version {{2.0.30}} would be awscli-exe-linux-aarch64-2.0.30.zip resulting in the following link: [https://awscli.amazonaws.com/awscli-exe-linux-aarch64-2.0.30.zip](https://awscli.amazonaws.com/awscli-exe-linux-aarch64-2.0.30.zip)

1. (Optional) Verifying the integrity of your downloaded zip file

   If you chose to manually download the AWS CLI installer package .zip in the above steps, you can use the following steps to verify the signatures by using the GnuPG tool.
