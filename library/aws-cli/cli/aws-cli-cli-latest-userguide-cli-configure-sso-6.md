---
title: "Configuring IAM Identity Center authentication with the AWS CLI: Legacy IAM Identity Center configuration file"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Configuring IAM Identity Center authentication with the AWS CLI: Legacy IAM Identity Center configuration file."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-sso.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-sso-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-sso-7.md
---

# Configuring IAM Identity Center authentication with the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuring IAM Identity Center authentication with the AWS CLI: Legacy IAM Identity Center configuration file.

## Legacy IAM Identity Center configuration file

<a name="cli-configure-sso-manual-legacy"></a>

Note
Automated token refresh isn't supported using the legacy non-refreshable configuration. We recommend using the SSO token configuration.

To manually add IAM Identity Center support to a named profile, you must add the following keys and values to the profile definition in the config file.
+ sso\_start\_url
+ sso\_region
+ sso\_account\_id
+ sso\_role\_name

You can include any other keys and values that are valid in the .aws/config file. The following example is an IAM Identity Center profile:

```
[profile {{my-sso-profile}}]
sso_start_url = {{https://my-sso-portal.awsapps.com/start}}
sso_region = {{us-west-2}}
sso_account_id = {{111122223333}}
sso_role_name = {{SSOReadOnlyRole}}
region = {{us-west-2}}
output = {{json}}
```

For dual-stack support:

```
[profile {{my-sso-profile}}]
sso_start_url = {{https://ssoins-1234567890abcdef.portal.us-east-1.app.aws}}
sso_region = {{us-west-2}}
sso_account_id = {{111122223333}}
sso_role_name = {{SSOReadOnlyRole}}
region = {{us-west-2}}
output = {{json}}
```

To run commands, you must first Sign in to an IAM Identity Center session to request and retrieve your temporary credentials.

For more information on the config and credentials files, see [Configuration and credential file settings in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md).

## Sign in to an IAM Identity Center session

<a name="cli-configure-sso-login"></a>

Note
The sign in process might prompt you to allow the AWS CLI access to your data. On the approval screen, the client name begins with botocore-client-, named for botocore, a Python library that the AWS CLI uses.

To retrieve and cache a set of IAM Identity Center credentials, run the following command for the AWS CLI to open your default browser and verify your IAM Identity Center log in.

```
$ aws sso login --profile {{my-dev-profile}}
SSO authorization page has automatically been opened in your default browser.
Follow the instructions in the browser to complete this authorization request.
Successfully logged into Start URL: https://my-sso-portal.awsapps.com/start
```

Your IAM Identity Center session credentials are cached and the AWS CLI uses them to securely retrieve AWS credentials for the IAM role specified in the profile.
