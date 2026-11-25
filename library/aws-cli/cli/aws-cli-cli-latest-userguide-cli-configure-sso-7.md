---
title: "Configuring IAM Identity Center authentication with the AWS CLI: If the AWS CLI can't open your browser"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Configuring IAM Identity Center authentication with the AWS CLI: If the AWS CLI can't open your browser."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-sso.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-sso-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-sso-8.md
---

# Configuring IAM Identity Center authentication with the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuring IAM Identity Center authentication with the AWS CLI: If the AWS CLI can't open your browser.

## If the AWS CLI can't open your browser

<a name="cli-configure-sso-login-browser"></a>

If the AWS CLI cannot automatically open your browser, instructions to manually start the sign in process are displayed based on the type of authorization you are using.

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

Device authorization URLs do not need to be opened on the same device you're signing in to and can be used for a device with or without a browser.

```
If the browser does not open or you wish to use a different device to
authorize this request, open the following URL:
{{https://device.sso.us-west-2.amazonaws.com/}}

Then enter the code:
{{QCFK-N451}}
```

You can also specify which sso-session profile to use when logging in using the --sso-session parameter of the aws sso login command. The sso-session option is not available for legacy IAM Identity Center.

```
$ aws sso login --sso-session {{my-dev-session}}
```

Starting with version 2.22.0, PKCE authorization is the default. To use device authorization for signing in, add the --use-device-code option.

```
$ aws sso login --profile {{my-dev-profile}} --use-device-code
```

## If the AWS CLI can't open your browser (cont. 1)

The authentication token is cached to disk under the ~/.aws/sso/cache directory with a filename based on the sso_start_url.

## Run a command with your IAM Identity Center profile

<a name="cli-configure-sso-use"></a>

Once logged in, you can use your credentials to invoke AWS CLI commands with the associated named profile. The following example shows a command using a profile:

```
$ aws sts get-caller-identity --profile {{my-dev-profile}}
```

As long as you are signed in to IAM Identity Center and those cached credentials are not expired, the AWS CLI automatically renews expired AWS credentials when needed. However, if your IAM Identity Center credentials expire, you must explicitly renew them by logging in to your IAM Identity Center account again.

## Sign out of your IAM Identity Center sessions

<a name="cli-configure-sso-logout"></a>

When you are done using your IAM Identity Center profile, you can let your credentials expire or run the following command to delete your cached credentials.

```
$ aws sso logout
Successfully signed out of all SSO profiles.
```

## Troubleshooting

<a name="cli-configure-sso-tshoot"></a>

If you come across issues using the AWS CLI, see [Troubleshooting errors for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-troubleshooting.md) for troubleshooting steps.
