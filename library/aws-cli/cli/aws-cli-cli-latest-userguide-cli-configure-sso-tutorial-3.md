---
title: "Tutorial: Using IAM Identity Center to run Amazon S3 commands in the AWS CLI: Configure your profile with the aws config"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso-tutorial.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Tutorial: Using IAM Identity Center to run Amazon S3 commands in the AWS CLI: Configure your profile with the aws config."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-sso-tutorial.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-sso-tutorial-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-sso-tutorial-4.md
---

# Tutorial: Using IAM Identity Center to run Amazon S3 commands in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso-tutorial.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tutorial: Using IAM Identity Center to run Amazon S3 commands in the AWS CLI: Configure your profile with the aws config.

## Configure your profile with the aws configure sso wizard (cont. 1)

When you use a vanity URL, the AWS CLI re-resolves the redirect each time you run aws sso login. If your organization fails over to a different Region, your next login automatically uses the new Region. No configuration changes are required.

Proof Key for Code Exchange (PKCE) authorization is used by default for the AWS CLI starting with version 2.22.0 and must be used on devices with a browser. To continue to use Device authorization, append the --use-device-code option.

```
$ aws configure sso {{--use-device-code}}
```

## Manual configuration using the config file

<a name="cli-configure-sso-tutorial-configure-manual"></a>

The sso-session section of the config file is used to group configuration variables for acquiring SSO access tokens, which can then be used to acquire AWS credentials. The following settings are used:
+ (Required) sso\_start\_url
+ (Required unless using a vanity URL that resolves to a region-carrying endpoint) sso\_region
+ sso\_account\_id
+ sso\_role\_name
+ sso\_registration\_scopes

You define an sso-session section and associate it to a profile. sso_region and sso_start_url must be set within the sso-session section. Typically, sso_account_id and sso_role_name must be set in the profile section so that the SDK can request SSO credentials.

The following example configures the SDK to request SSO credentials and supports automated token refresh:

```
[profile {{my-dev-profile}}]
sso_session = {{my-sso}}
sso_account_id = {{111122223333}}
sso_role_name = {{SampleRole}}

[sso-session {{my-sso}}]
sso_region = {{us-east-1}}
sso_start_url = {{https://my-sso-portal.awsapps.com/start}}
sso_registration_scopes = {{sso:account:access}}
```

For dual-stack support, use the dual-stack SSO start URL format:

```
[profile {{my-dev-profile}}]
sso_session = {{my-sso}}
sso_account_id = {{111122223333}}
sso_role_name = {{SampleRole}}

[sso-session {{my-sso}}]
sso_region = {{us-east-1}}
sso_start_url = {{https://ssoins-1234567890abcdef.portal.us-east-1.app.aws}}
sso_registration_scopes = {{sso:account:access}}
```

The authentication token is cached to disk under the ~/.aws/sso/cache directory with a filename based on the session name.

## Step 6: Log in to IAM Identity Center

<a name="cli-configure-sso-tutorial-login.title"></a>

Note
The sign in process might prompt you to allow the AWS CLI access to your data. On the approval screen, the client name begins with botocore-client-, named for botocore, a Python library that the AWS CLI uses.

To retrieve and cache your IAM Identity Center credentials, run the following command for the AWS CLI to open your default browser and verify your IAM Identity Center log in.

```
$ aws sso login --profile {{my-dev-profile}}
```

Starting with version 2.22.0, PKCE authorization is the default. To use device authorization for signing in, add the --use-device-code option.

```
$ aws sso login --profile {{my-dev-profile}} --use-device-code
```

## Step 7: Run Amazon S3 commands

<a name="cli-configure-sso-tutorial-commands"></a>

To list the buckets you created earlier, use the [aws s3 ls](https://docs.aws.amazon.com/cli/latest/reference/s3/ls.html) command. The following example lists all of your Amazon S3 buckets.

```
$ aws s3 ls
2018-12-11 17:08:50 my-bucket
2018-12-14 14:55:44 my-bucket2
```

## Step 8: Log out of IAM Identity Center

<a name="cli-configure-sso-tutorial-logout"></a>

When you are done using your IAM Identity Center profile, run the following command to delete your cached credentials.

```
$ aws sso logout
Successfully signed out of all SSO profiles.
```

## Step 9: Clean up resources

<a name="cli-configure-sso-tutorial-cleanup"></a>

After you're done with this tutorial, clean up any resources you created during this tutorial that you no longer need, including Amazon S3 buckets.

## Troubleshooting

<a name="cli-configure-sso-tutorial-tshoot"></a>

If you come across issues using the AWS CLI, see [Troubleshooting errors for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-troubleshooting.md) for common troubleshooting steps.
