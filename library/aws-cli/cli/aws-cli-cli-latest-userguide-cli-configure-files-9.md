---
title: "Configuration and credential file settings in the AWS CLI: Setting new configuration and credentials command examples (c"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Configuration and credential file settings in the AWS CLI: Setting new configuration and credentials command examples (c."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files-10.md
---

# Configuration and credential file settings in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuration and credential file settings in the AWS CLI: Setting new configuration and credentials command examples (c.

## Setting new configuration and credentials command examples (cont. 2)

```
$ aws configure sso
SSO session name (Recommended):
SSO start URL [None]: {{https://my-sso-portal.awsapps.com/start}}
SSO region [None]:{{us-east-1}}

SSO authorization page has automatically been opened in your default browser.
Follow the instructions in the browser to complete this authorization request.

There are 2 AWS accounts available to you.
> DeveloperAccount, developer-account-admin@example.com ({{111122223333}})
  ProductionAccount, production-account-admin@example.com ({{444455556666}})

Using the account ID {{111122223333}}

There are 2 roles available to you.
> ReadOnly
  FullAccess

Using the role name "ReadOnly"

CLI default client Region [None]: {{us-west-2}}
CLI default output format [None]: {{json}}
CLI profile name [123456789011_ReadOnly]: {{user1}}
```

#### [ Short-term credentials ]

This example is for the short-term credentials from AWS Identity and Access Management. The aws configure wizard is used to set initial values and then the aws configure set command assigns the last value needed. For more information, see [Authenticating with short-term credentials for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-authentication-short-term.md).

```
$ aws configure
AWS Access Key ID [None]: {{AKIAIOSFODNN7EXAMPLE}}
AWS Secret Access Key [None]: {{wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY}}
Default region name [None]: {{us-west-2}}
Default output format [None]: {{json}}
$ aws configure set aws_session_token {{fcZib3JpZ2luX2IQoJb3JpZ2luX2IQoJb3JpZ2luX2IQoJb3JpZ2luX2IQoJb3JpZVERYLONGSTRINGEXAMPLE}}
```

#### [ IAM role ]

## Setting new configuration and credentials command examples (cont. 3)

This example is for assuming an IAM role. Profiles that use IAM roles pull credentials from another profile, and then apply IAM role permissions. In the following examples, default is the source profile for credentials and user1 borrows the same credentials then assumes a new role. There is no wizard for this process, therefore each value is set using the aws configure set command. For more information, see [Using an IAM role in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-role.md).

```
$ aws configure set role_arn {{arn:aws:iam::123456789012:role/defaultrole}}
$ aws configure set source_profile {{default}}
$ aws configure set role_session_name {{session_user1}}
$ aws configure set region {{us-west-2}}
$ aws configure set output {{json}}
```

#### [ Amazon EC2 instance metadata credentials ]

This example is for the credentials obtained from the hosting Amazon EC2 instance metadata. There is no wizard for this process, therefore each value is set using the aws configure set command. For more information, see [Using Amazon EC2 instance metadata as credentials in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-metadata.md).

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

## Setting new configuration and credentials command examples (cont. 4)

```
$ aws configure
AWS Access Key ID [None]: {{AKIAIOSFODNN7EXAMPLE}}
AWS Secret Access Key [None]: {{wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY}}
Default region name [None]: {{us-west-2}}
Default output format [None]: {{json}}
```
