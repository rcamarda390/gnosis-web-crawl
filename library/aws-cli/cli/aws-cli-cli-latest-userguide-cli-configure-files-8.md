---
title: "Configuration and credential file settings in the AWS CLI: Set and view configuration settings using commands (cont. 4)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Configuration and credential file settings in the AWS CLI: Set and view configuration settings using commands (cont. 4)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files-9.md
---

# Configuration and credential file settings in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuration and credential file settings in the AWS CLI: Set and view configuration settings using commands (cont. 4).

## Set and view configuration settings using commands (cont. 4)

```
$ aws configure export-credentials
{
  "Version": 1,
  "AccessKeyId": "AKIAIOSFODNN7EXAMPLE",
  "SecretAccessKey": "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
}
```
To export a specific profile and format, use the --profile and --format options. The format options are as follows:
+ (default)process ‐ The JSON format supported by the AWS SDKs and Tools credential_process configuration.
+ env ‐ Environment variables in exported shell format.
+ env-no-export ‐ Non-exported environment variables in shell format.
+ powershell ‐ Environment variables in PowerShell format.
+ windows-cmd ‐ Environment variables in Windows Command Line format.
The following example exports the user1 profile to an exported shell format.

```
$ aws configure export-credentials {{--profile user1 --format env}}
export AWS_ACCESS_KEY_ID=AKIAIOSFODNN7EXAMPLE
export AWS_SECRET_ACCESS_KEY=wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY
```

## Setting new configuration and credentials command examples

<a name="cli-configure-files-examples"></a>

The following examples show configuring a default profile with credentials, region, and output specified for different authentication methods.

#### [ Console sessions as short-term credentials ]

This example lets you use your existing console credentials with the aws login command. This sign in method can be used with root credentials created during initial account set up, an IAM user, or a federated identity from your identity provider. For more information, see [Login for AWS local development using console credentials](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-sign-in.md).

```
$ aws login
No AWS region has been configured. The AWS region is the geographic location of your AWS resources.

If you've used AWS before and already have resources in your account, tell us which region they were
created in. If you haven't created resources in your account before, you can pick the region closest to you:
https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions.html. You are able to change
the region in the CLI at any time with the command `aws configure set region NEW_REGION`.

AWS Region [us-east-1]: us-east-1
Attempting to open the login page for `us-east-1` in your default browser. If the browser does not open,
use the following URL to complete your login:

https://us-east-1.signin.aws.amazon.com/v1/authorize<abbreviated>

If you cannot connect to this URL, make sure that you have specified a valid region.

Waiting for login...

Logged in with role `arn:aws:sts::012345678910:user/iam-user`, and configured profile
`default` to use `us-east-1`. This session will expire on October 14, 2025 at 2:04 PST. After this time, you
can renew your session with `aws login`.
```

#### [ IAM Identity Center (SSO) ]

## Setting new configuration and credentials command examples (cont. 1)

This example is for AWS IAM Identity Center using the aws configure sso wizard. For more information, see [Configuring IAM Identity Center authentication with the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-sso.md).

```
$ aws configure sso
SSO session name (Recommended): {{my-sso}}
SSO start URL [None]: {{https://my-sso-portal.awsapps.com/start}}
SSO region [None]:{{us-east-1}}

Attempting to automatically open the SSO authorization page in your default browser.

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

#### [ IAM Identity Center (Legacy SSO) ]

This example is for the legacy method of AWS IAM Identity Center using the aws configure sso wizard. To use the legacy SSO, leave the session name blank. For more information, see [Configuring IAM Identity Center authentication with the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-sso.md).
