---
title: "Configuration and credential file settings in the AWS CLI: Section type: profile (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Configuration and credential file settings in the AWS CLI: Section type: profile (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files-3.md
---

# Configuration and credential file settings in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuration and credential file settings in the AWS CLI: Section type: profile (cont. 1).

## Section type: profile (cont. 1)

```
[default]
sso_start_url = {{https://my-sso-portal.awsapps.com/start}}
sso_region = {{us-east-1}}
sso_account_id = {{111122223333}}
sso_role_name = {{readOnly}}
region = {{us-west-2}}
output = {{text}}

[profile user1]
sso_start_url = {{https://my-sso-portal.awsapps.com/start}}
sso_region = {{us-east-1}}
sso_account_id = {{444455556666}}
sso_role_name = {{readOnly}}
region = {{us-east-1}}
output = {{json}}
```

#### [ Short-term credentials ]

This example is for the short-term credentials from AWS Identity and Access Management. For more information, see [Authenticating with short-term credentials for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-authentication-short-term.md).

Credentials file

```
[default]
aws_access_key_id={{ASIAIOSFODNN7EXAMPLE}}
aws_secret_access_key={{wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY}}
aws_session_token = {{IQoJb3JpZ2luX2IQoJb3JpZ2luX2IQoJb3JpZ2luX2IQoJb3JpZ2luX2IQoJb3JpZVERYLONGSTRINGEXAMPLE}}

[user1]
aws_access_key_id={{ASIAI44QH8DHBEXAMPLE}}
aws_secret_access_key={{je7MtGbClwBF/2Zp9Utk/h3yCo8nvbEXAMPLEKEY}}
aws_session_token = {{fcZib3JpZ2luX2IQoJb3JpZ2luX2IQoJb3JpZ2luX2IQoJb3JpZ2luX2IQoJb3JpZVERYLONGSTRINGEXAMPLE}}
```

Config file

```
[default]
region={{us-west-2}}
output={{json}}

[profile user1]
region={{us-east-1}}
output={{text}}
```

#### [ IAM role ]

This example is for assuming an IAM role. Profiles that use IAM roles pull credentials from another profile, and then apply IAM role permissions. In the following examples, default is the source profile for credentials and user1 borrows the same credentials then assumes a new role. For more information, see [Using an IAM role in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-role.md).

Credentials file

The credentials file depends on what authentication your source profile uses. For the following example, the source profile uses short-term credentials.

## Section type: profile (cont. 2)

```
[default]
aws_access_key_id={{ASIAIOSFODNN7EXAMPLE}}
aws_secret_access_key={{wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY}}
aws_session_token = {{IQoJb3JpZ2luX2IQoJb3JpZ2luX2IQoJb3JpZ2luX2IQoJb3JpZ2luX2IQoJb3JpZVERYLONGSTRINGEXAMPLE}}
```

Config file

```
[default]
region={{us-west-2}}
output={{json}}

[profile user1]
role_arn={{arn:aws:iam::777788889999:role/user1role}}
source_profile={{default}}
role_session_name={{session_user1}}
region={{us-east-1}}
output={{text}}
```

#### [ Amazon EC2 instance metadata credentials ]

This example is for the credentials obtained from the hosting Amazon EC2 instance metadata. For more information, see [Using Amazon EC2 instance metadata as credentials in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-metadata.md).

Credentials file

The credentials file is not used for this authentication method.

Config file

```
[default]
role_arn={{arn:aws:iam::123456789012:role/defaultrole}}
credential_source={{Ec2InstanceMetadata}}
region={{us-west-2}}
output={{json}}

[profile user1]
role_arn={{arn:aws:iam::777788889999:role/user1role}}
credential_source={{Ec2InstanceMetadata}}
region={{us-east-1}}
output={{text}}
```

#### [ Long-term credentials ]

Warning
To avoid security risks, don't use IAM users for authentication when developing purpose-built software or working with real data. Instead, use federation with an identity provider such as [AWS IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/what-is.html).

This example is for the long-term credentials from AWS Identity and Access Management. For more information, see [Authenticating using IAM user credentials for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-authentication-user.md).

Credentials file

```
[default]
aws_access_key_id={{AKIAIOSFODNN7EXAMPLE}}
aws_secret_access_key={{wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY}}

[user1]
aws_access_key_id={{AKIAI44QH8DHBEXAMPLE}}
aws_secret_access_key={{je7MtGbClwBF/2Zp9Utk/h3yCo8nvbEXAMPLEKEY}}
```

Config file

## Section type: profile (cont. 3)

```
[default]
region={{us-west-2}}
output={{json}}

[profile user1]
region={{us-east-1}}
output={{text}}
```

For more information and additional authorization and credential methods see, see [Authenticating using IAM user credentials for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-authentication-user.md).
