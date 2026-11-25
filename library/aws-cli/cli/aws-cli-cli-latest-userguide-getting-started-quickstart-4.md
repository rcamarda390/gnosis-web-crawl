---
title: "Setting up the AWS CLI: Configuring using AWS CLI commands (cont. 4)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-quickstart.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Setting up the AWS CLI: Configuring using AWS CLI commands (cont. 4)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-quickstart.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-quickstart-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-quickstart-5.md
---

# Setting up the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-quickstart.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Setting up the AWS CLI: Configuring using AWS CLI commands (cont. 4).

## Configuring using AWS CLI commands (cont. 4)

```
$ aws configure set role_arn {{arn:aws:iam::123456789012:role/defaultrole}}
$ aws configure set credential_source {{Ec2InstanceMetadata}}
$ aws configure set region {{us-west-2}}
$ aws configure set output {{json}}
```

#### [ Long-term credentials ]

Warning
To avoid security risks, don't use IAM users for authentication when developing purpose-built software or working with real data. Instead, use federation with an identity provider such as [AWS IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/what-is.html).

This example is for the long-term credentials from AWS Identity and Access Management. For more information, see [Authenticating using IAM user credentials for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-authentication-user.md).

```
$ aws configure
AWS Access Key ID [None]: {{AKIAIOSFODNN7EXAMPLE}}
AWS Secret Access Key [None]: {{wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY}}
Default region name [None]: {{us-west-2}}
Default output format [None]: {{json}}
```

For more detailed information on authentication and credential methods see [Authentication and access credentials for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-authentication.md).

## Manually editing the credentials and config files

<a name="getting-started-quickstart-new-file"></a>

When copy and pasting information, we suggest manually editing the config and credentials file. Based on the credential method you prefer, the files are setup in a different way.

The files are stored in your home directory under the .aws folder. Where you find your home directory location varies based on the operating system, but is referred to using the environment variables %UserProfile% in Windows and $HOME or ~ (tilde) in Unix-based systems. For more information on where these settings are stored, see [Where are configuration settings stored?](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md).

The following examples show a default profile and a profile named user1 and use sample values. Replace sample values with your own. For more information on the credentials and config files, see [Configuration and credential file settings in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md).

#### [ IAM Identity Center (SSO) ]

This example is for AWS IAM Identity Center. For more information, see [Configuring IAM Identity Center authentication with the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-sso.md).

Credentials file

The credentials file is not used for this authentication method.

Config file

```
[default]
sso_session = {{my-sso}}
sso_account_id = {{111122223333}}
sso_role_name = {{readOnly}}
region = {{us-west-2}}
output = {{text}}

[profile user1]
sso_session = {{my-sso}}
sso_account_id = {{444455556666}}
sso_role_name = {{readOnly}}
region = {{us-east-1}}
output = {{json}}

[sso-session {{my-sso}}]
sso_region = {{us-east-1}}
sso_start_url = {{https://my-sso-portal.awsapps.com/start}}
sso_registration_scopes = {{sso:account:access}}
```

#### [ IAM Identity Center (Legacy SSO) ]

This example is for the legacy method of AWS IAM Identity Center. For more information, see [Configuring IAM Identity Center authentication with the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-sso.md).

Credentials file

The credentials file is not used for this authentication method.
