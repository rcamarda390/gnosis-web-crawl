---
title: "Amazon Cognito Identity Provider examples using AWS CLI: admin-set-user-settings"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Cognito Identity Provider examples using AWS CLI: admin-set-user-settings."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-10.md
---

# Amazon Cognito Identity Provider examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Cognito Identity Provider examples using AWS CLI: admin-set-user-settings.

## admin-set-user-settings

<a name="cognito-identity-provider_AdminSetUserSettings_cli_topic"></a>

The following code example shows how to use admin-set-user-settings.

AWS CLI
To set user settings
The following admin-set-user-settings example sets the MFA delivery preference for username diego@example.com to EMAIL.

```
aws cognito-idp admin-set-user-settings \
    --user-pool-id {{us-west-2_aaaaaaaaa}} \
    --username {{diego@example.com}} \
    --mfa-options {{DeliveryMedium=EMAIL}}
```
This command produces no output.
For more information, see [Adding MFA to a user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-mfa.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [AdminSetUserSettings](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/admin-set-user-settings.html) in *AWS CLI Command Reference*.

## admin-update-auth-event-feedback

<a name="cognito-identity-provider_AdminUpdateAuthEventFeedback_cli_topic"></a>

The following code example shows how to use admin-update-auth-event-feedback.

AWS CLI
To provide feedback for an authorization event
The following admin-update-auth-event-feedback example sets the feedback value for an authorization event identified by event-id to Valid.

```
aws cognito-idp admin-update-auth-event-feedback \
    --user-pool-id {{us-west-2_aaaaaaaaa}} \
    --username {{diego@example.com}} \
    --event-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --feedback-value {{Valid}}
```
This command produces no output.
For more information, see [Working with adaptive authentication](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pool-settings-adaptive-authentication.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [AdminUpdateAuthEventFeedback](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/admin-update-auth-event-feedback.html) in *AWS CLI Command Reference*.

## admin-update-device-status

<a name="cognito-identity-provider_AdminUpdateDeviceStatus_cli_topic"></a>

The following code example shows how to use admin-update-device-status.

AWS CLI
To update device status
The following admin-update-device-status example sets the device remembered status for the device identified by device-key to not\_remembered.

```
aws cognito-idp admin-update-device-status \
    --user-pool-id {{us-west-2_aaaaaaaaa}} \
    --username {{diego@example.com}} \
    --device-key {{xxxx}} \
    --device-remembered-status {{not_remembered}}
```
This command produces no output.
For more information, see [Working with user devices in your user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [AdminUpdateDeviceStatus](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/admin-update-device-status.html) in *AWS CLI Command Reference*.

## admin-update-user-attributes

<a name="cognito-identity-provider_AdminUpdateUserAttributes_cli_topic"></a>

The following code example shows how to use admin-update-user-attributes.

AWS CLI
To update user attributes
The following admin-update-user-attributes example updates a custom user attribute CustomAttr1 for user diego@example.com.

```
aws cognito-idp admin-update-user-attributes \
    --user-pool-id {{us-west-2_aaaaaaaaa}} \
    --username {{diego@example.com}} \
    --user-attributes Name="custom:CustomAttr1",Value="Purple"
```
This command produces no output.
For more information, see [Working with user attributes](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-attributes.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [AdminUpdateUserAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/admin-update-user-attributes.html) in *AWS CLI Command Reference*.
