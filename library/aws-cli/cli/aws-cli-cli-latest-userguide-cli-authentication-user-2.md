---
title: "Authenticating using IAM user credentials for the AWS CLI: Using aws configure"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-authentication-user.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Authenticating using IAM user credentials for the AWS CLI: Using aws configure."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-authentication-user.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-authentication-user-3.md
---

# Authenticating using IAM user credentials for the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-authentication-user.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Authenticating using IAM user credentials for the AWS CLI: Using aws configure.

## Using aws configure

<a name="cli-authentication-user-configure-wizard"></a>

For general use, the aws configure command is the fastest way to set up your AWS CLI installation. This configure wizard prompts you for each piece of information you need to get started. Unless otherwise specified by using the --profile option, the AWS CLI stores this information in the default profile.

The following example configures a default profile using sample values. Replace them with your own values as described in the following sections.

```
$ aws configure
AWS Access Key ID [None]: {{AKIAIOSFODNN7EXAMPLE}}
AWS Secret Access Key [None]: {{wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY}}
Default region name [None]: {{us-west-2}}
Default output format [None]: {{json}}
```

The following example configures a profile named userprod using sample values. Replace them with your own values as described in the following sections.

```
$ aws configure --profile {{userprod}}
AWS Access Key ID [None]: {{AKIAIOSFODNN7EXAMPLE}}
AWS Secret Access Key [None]: {{wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY}}
Default region name [None]: {{us-west-2}}
Default output format [None]: {{json}}
```

## Importing access keys via .CSV file

<a name="cli-authentication-user-configure-csv"></a>

Instead of using aws configure to enter in access keys, you can import the plain text .csv file you downloaded after you created your access keys.

The .csv file must contain the following headers.
+ User Name - This column must be added to your .csv. This is used to create the profile name used in the the config and credentials files when you import.
+ Access key ID
+ Secret access key

Note
During initial access keys creation, once you close the Download .csv file dialog box, you cannot access your secret access key after you close the dialog box. If you need a .csv file, you'll need to create one yourself with the required headers and your stored access keys information. If you do not have access to your access keys information, you need to create a new access keys.

To import the .csv file, use the aws configure import command with the --csv option as follows:

```
$ aws configure import --csv {{file://credentials.csv}}
```

For more information, see aws\_configure\_import.

## Directly editing the config and credentials files

<a name="cli-authentication-user-configure-csv.titlecli-authentication-user-configure-file"></a>

To directly edit the config and credentials files, perform the following.

1. Create or open the shared AWS credentials file. This file is ~/.aws/credentials on Linux and macOS systems, and %USERPROFILE%\.aws\credentials on Windows. For more information, see [Configuration and credential file settings in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md).

1. Add the following text to the shared credentials file. Replace the sample values in the .csv file that you downloaded earlier and save the file.

   ```
   [default]
   aws_access_key_id = AKIAIOSFODNN7EXAMPLE
   aws_secret_access_key = wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY
   ```
