---
title: "Authenticating using IAM user credentials for the AWS CLI: (Optional) Using multi-factor authentication with your IAM us"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-authentication-user.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Authenticating using IAM user credentials for the AWS CLI: (Optional) Using multi-factor authentication with your IAM us."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-authentication-user.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-authentication-user-2.md
---

# Authenticating using IAM user credentials for the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-authentication-user.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Authenticating using IAM user credentials for the AWS CLI: (Optional) Using multi-factor authentication with your IAM us.

## (Optional) Using multi-factor authentication with your IAM user credentials

<a name="cli-authentication-user-configure-csv.titlecli-authentication-user-mfa"></a>

For additional security, you can use a one-time key generated from a multi-factor authentication (MFA) device, a U2F device, or mobile app when you attempt to make a call.

With your MFA enabled IAM user, run the [aws configure mfa-login](https://docs.aws.amazon.com/cli/latest/reference/configure/mfa-login.html) command to configure a new profile to use with multi-factor authentication (MFA) for the specified profile. If no profile is specified, the MFA is based on the default profile. If no default profile is configured, the mfa-login command prompts you for you AWS credentials before asking for your MFA information. The following command example uses your default configuration and creates an MFA profile.

```
$ aws configure mfa-login
MFA serial number or ARN: {{arn:aws:iam::123456789012:mfa/MFADeviceName}}
MFA token code: {{123456}}
Profile to update [session-MFADeviceName]:
Temporary credentials written to profile 'session-MFADeviceName'
Credentials will expire at 2023-05-19 18:06:10 UTC
To use these credentials, specify --profile session-MFADeviceName when running AWS CLI commands
```

To update an existing profile, use the --update-profile parameter.

```
$ aws configure mfa-login --profile {{myprofile}} --update-profile {{mfaprofile}}
MFA token code: {{123456}}
Temporary credentials written to profile 'mfaprofile'
Credentials will expire at 2023-05-19 18:06:10 UTC
To use these credentials, specify --profile mfaprofile when running AWS CLI commands
```

This command currently supports only hardware or software based one-time password (OTP) authenticators. Passkeys and U2F devices are not currently supported with this command.

To use your MFA profile, use the --profile option with your commands.

```
$ aws s3 ls --profile {{mfaprofile}}
```

## (Optional) Using multi-factor authentication with your IAM user credentials (cont. 1)

For more information on using MFA with IAM, including how to assign MFA to an IAM user, see [AWS Multi-factor authentication in IAM ](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa.html) in the *AWS Identity and Access Management User Guide*.
