---
title: "Amazon Cognito Identity Provider examples using AWS CLI: admin-disable-provider-for-user"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Cognito Identity Provider examples using AWS CLI: admin-disable-provider-for-user."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-4.md
---

# Amazon Cognito Identity Provider examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Cognito Identity Provider examples using AWS CLI: admin-disable-provider-for-user.

## admin-disable-provider-for-user

<a name="cognito-identity-provider_AdminDisableProviderForUser_cli_topic"></a>

The following code example shows how to use admin-disable-provider-for-user.

AWS CLI
To unlink a federated user from a local user profile
The following admin-disable-provider-for-user example disconnects a Google user from their linked local profile.

```
aws cognito-idp admin-disable-provider-for-user \
    --user-pool-id {{us-west-2_EXAMPLE}} \
    --user {{ProviderAttributeName=Cognito_Subject,ProviderAttributeValue=0000000000000000,ProviderName=Google}}
```
This command produces no output.
For more information, see [Linking federated users to an existing user profile](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-identity-federation-consolidate-users.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [AdminDisableProviderForUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/admin-disable-provider-for-user.html) in *AWS CLI Command Reference*.

## admin-disable-user

<a name="cognito-identity-provider_AdminDisableUser_cli_topic"></a>

The following code example shows how to use admin-disable-user.

AWS CLI
To prevent sign-in by a user
The following admin-disable-user example prevents sign-in by the user diego@example.com.

```
aws cognito-idp admin-disable-user \
    --user-pool-id {{us-west-2_EXAMPLE}} \
    --username {{diego@example.com}}
```
This command produces no output.
For more information, see [Managing users](https://docs.aws.amazon.com/cognito/latest/developerguide/managing-users.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [AdminDisableUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/admin-disable-user.html) in *AWS CLI Command Reference*.

## admin-enable-user

<a name="cognito-identity-provider_AdminEnableUser_cli_topic"></a>

The following code example shows how to use admin-enable-user.

AWS CLI
To enable sign-in by a user
The following admin-enable-user example enables sign-in by the user diego@example.com.

```
aws cognito-idp admin-enable-user \
    --user-pool-id {{us-west-2_EXAMPLE}} \
    --username {{diego@example.com}}
```
This command produces no output.
For more information, see [Managing users](https://docs.aws.amazon.com/cognito/latest/developerguide/managing-users.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [AdminEnableUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/admin-enable-user.html) in *AWS CLI Command Reference*.

## admin-forget-device

<a name="cognito-identity-provider_AdminForgetDevice_cli_topic"></a>

The following code example shows how to use admin-forget-device.

AWS CLI
To forget a device
The following admin-forget-device example forgets a device for username jane@example.com.

```
aws cognito-idp admin-forget-device \
    --user-pool-id {{us-west-2_aaaaaaaaa}} \
    --username {{jane@example.com}} \
    --device-key {{us-west-2_abcd_1234-5678}}
```
This command produces no output.
For more information, see [Working with user devices in your user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [AdminForgetDevice](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/admin-forget-device.html) in *AWS CLI Command Reference*.
