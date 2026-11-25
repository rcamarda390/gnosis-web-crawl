---
title: "IAM examples using AWS CLI: resync-mfa-device"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use IAM examples using AWS CLI: resync-mfa-device."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-48.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-50.md
---

# IAM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use IAM examples using AWS CLI: resync-mfa-device.

## resync-mfa-device

<a name="iam_ResyncMfaDevice_cli_topic"></a>

The following code example shows how to use resync-mfa-device.

AWS CLI
To synchronize an MFA device
The following resync-mfa-device example synchronizes the MFA device that is associated with the IAM user Bob and whose ARN is arn:aws:iam::123456789012:mfa/BobsMFADevice with an authenticator program that provided the two authentication codes.

```
aws iam resync-mfa-device \
    --user-name {{Bob}} \
    --serial-number {{arn:aws:iam::123456789012:mfa/BobsMFADevice}} \
    --authentication-code1 {{123456}} \
    --authentication-code2 {{987654}}
```
This command produces no output.
For more information, see [Using multi-factor authentication (MFA) in AWS](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa.html) in the *AWS IAM User Guide*.
+  For API details, see [ResyncMfaDevice](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/resync-mfa-device.html) in *AWS CLI Command Reference*.

## set-default-policy-version

<a name="iam_SetDefaultPolicyVersion_cli_topic"></a>

The following code example shows how to use set-default-policy-version.

AWS CLI
To set the specified version of the specified policy as the policy's default version.
The following set-default-policy-version example sets the v2 version of the policy whose ARN is arn:aws:iam::123456789012:policy/MyPolicy as the default active version.

```
aws iam set-default-policy-version \
    --policy-arn {{arn:aws:iam::123456789012:policy/MyPolicy}} \
    --version-id {{v2}}
```
This command produces no output.
For more information, see [Policies and permissions in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html) in the *AWS IAM User Guide*.
+  For API details, see [SetDefaultPolicyVersion](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/set-default-policy-version.html) in *AWS CLI Command Reference*.

## set-security-token-service-preferences

<a name="iam_SetSecurityTokenServicePreferences_cli_topic"></a>

The following code example shows how to use set-security-token-service-preferences.

AWS CLI
To set the global endpoint token version
The following set-security-token-service-preferences example configures Amazon STS to use version 2 tokens when you authenticate against the global endpoint.

```
aws iam set-security-token-service-preferences \
    --global-endpoint-token-version {{v2Token}}
```
This command produces no output.
For more information, see [Managing AWS STS in an AWS Region](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_enable-regions.html) in the *AWS IAM User Guide*.
+  For API details, see [SetSecurityTokenServicePreferences](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/set-security-token-service-preferences.html) in *AWS CLI Command Reference*.
