---
title: "Setting up the AWS CLI: Configuring using AWS CLI commands"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-quickstart.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Setting up the AWS CLI: Configuring using AWS CLI commands."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-quickstart.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-quickstart-3.md
---

# Setting up the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-quickstart.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Setting up the AWS CLI: Configuring using AWS CLI commands.

## Configuring using AWS CLI commands

<a name="getting-started-quickstart-new-command"></a>

For general use, the aws configure or aws configure sso commands in your preferred terminal are the fastest way to set up your AWS CLI installation. Based on the credential method you prefer, the AWS CLI prompts you for the relevant information. By default, the information in this profile is used when you run an AWS CLI command that doesn't explicitly specify a profile to use.

For more information on the credentials and config files, see [Configuration and credential file settings in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md).

#### [ Console sessions as short-term credentials ]

This example lets you use your existing console credentials with the aws login command. This sign in method can be used with root credentials created during initial account set up, an IAM user, or a federated identity from your identity provider. For more information, see [Login for AWS local development using console credentials](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-sign-in.md).

## Configuring using AWS CLI commands (cont. 1)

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

This example is for AWS IAM Identity Center using the aws configure sso wizard. For more information, see [Configuring IAM Identity Center authentication with the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-sso.md).
