---
title: "Configuring IAM Identity Center authentication with the AWS CLI: Configure your profile with the aws configure sso wizar"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Configuring IAM Identity Center authentication with the AWS CLI: Configure your profile with the aws configure sso wizar."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-sso.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-sso-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-sso-4.md
---

# Configuring IAM Identity Center authentication with the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuring IAM Identity Center authentication with the AWS CLI: Configure your profile with the aws configure sso wizar.

## Configure your profile with the aws configure sso wizard (cont. 1)

1. The AWS CLI attempts to open your default browser for the sign in process of your IAM Identity Center account. This process might prompt you to allow the AWS CLI access to your data. On the approval screen, the client name begins with botocore-client-, named for botocore, a Python library that the AWS CLI uses.
   + If the AWS CLI cannot open the browser, instructions to manually start the sign in process are displayed based on the type of authorization you are using.

#### [ PKCE authorization ]

     Proof Key for Code Exchange (PKCE) authorization is used by default for the AWS CLI starting with version 2.22.0. The URL displayed is a unique URL starting with:
     + IPv4: {{https://oidc.us-east-1.amazonaws.com/authorize}}
     + Dual-stack: {{https://oidc.us-east-1.api.aws/authorize}}

     PKCE authorization URLs must be opened on the same device you're signing in to and must be used for a device with a browser.

     ```
     Attempting to automatically open the SSO authorization page in your
     default browser.
     If the browser does not open or you wish to use a different device to
     authorize the request, open the following URL:

     {{https://oidc.us-east-1.amazonaws.com/authorize?<abbreviated>}}
     ```

#### [ Device authorization ]

     The OAuth 2.0 device authorization is used by the AWS CLI for versions older than 2.22.0. You can enable this method on newer versions by using the --use-device-code option.

     Device authorization URLs do not need to be opened on the same device you're signing in to and can be used for a device with or without a browser. The endpoint format depends on your configuration:
     + IPv4: {{https://device.sso.us-west-2.amazonaws.com/}}
     + Dual-stack: {{https://device.sso.us-west-2.api.aws/}}

## Configure your profile with the aws configure sso wizard (cont. 2)

     ```
     If the browser does not open or you wish to use a different device to
     authorize this request, open the following URL:
     {{https://device.sso.us-west-2.amazonaws.com/}}

     Then enter the code:
     {{QCFK-N451}}
     ```

1. Select the AWS account to use from the displayed list. If you are authorized to use only one account, the AWS CLI automatically selects that account and skips the prompt.

   ```
   There are 2 AWS accounts available to you.
   > DeveloperAccount, developer-account-admin@example.com ({{123456789011}})
     ProductionAccount, production-account-admin@example.com ({{123456789022}})
   ```

1. Select the IAM role to use from the displayed list. If there is only one role available, the AWS CLI automatically selects that role and skips the prompt.

   ```
   Using the account ID {{123456789011}}
   There are 2 roles available to you.
   > ReadOnly
     FullAccess
   ```

1. Specify the [default output format](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md), the [default AWS Region](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md) to send commands to, and a [name for the profile](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md). If you specify default as the profile name, this profile becomes the default profile used. In the following example, the user enters a default Region, default output format, and the name of the profile.

   ```
   Default client Region [None]: {{us-west-2}}<ENTER>
   CLI default output format (json if not specified) [None]: {{json}}<ENTER>
   Profile name [123456789011_ReadOnly]: {{my-dev-profile}}<ENTER>
   ```

1. A final message describes the completed profile configuration. You can now use this profile to request credentials. Use the aws sso login command to request and retrieve the credentials needed to run commands. For instructions, see Sign in to an IAM Identity Center session.
