---
title: "Amazon Cognito Identity Provider examples using AWS CLI: update-auth-event-feedback"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Cognito Identity Provider examples using AWS CLI: update-auth-event-feedback."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-51.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-53.md
---

# Amazon Cognito Identity Provider examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Cognito Identity Provider examples using AWS CLI: update-auth-event-feedback.

## update-auth-event-feedback

<a name="cognito-identity-provider_UpdateAuthEventFeedback_cli_topic"></a>

The following code example shows how to use update-auth-event-feedback.

AWS CLI
To update auth event feedback
The following update-auth-event-feedback example updates authorization event feedback. It marks the event "Valid".

```
aws cognito-idp update-auth-event-feedback \
    --user-pool-id {{us-west-2_aaaaaaaaa}} \
    --username {{diego@example.com}} \
    --event-id {{EVENT_ID}} \
    --feedback-token {{FEEDBACK_TOKEN}} \
    --feedback-value {{"Valid"}}
```
This command produces no output.
For more information, see [Working with adaptive authentication](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pool-settings-adaptive-authentication.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [UpdateAuthEventFeedback](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/update-auth-event-feedback.html) in *AWS CLI Command Reference*.

## update-device-status

<a name="cognito-identity-provider_UpdateDeviceStatus_cli_topic"></a>

The following code example shows how to use update-device-status.

AWS CLI
To update device status
The following update-device-status example updates the status for a device to "not\_remembered".

```
aws cognito-idp update-device-status \
    --access-token {{ACCESS_TOKEN}} \
    --device-key {{DEVICE_KEY}} \
    --device-remembered-status {{"not_remembered"}}
```
This command produces no output.
For more information, see [Working with user devices in your user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [UpdateDeviceStatus](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/update-device-status.html) in *AWS CLI Command Reference*.

## update-group

<a name="cognito-identity-provider_UpdateGroup_cli_topic"></a>

The following code example shows how to use update-group.

AWS CLI
To update a group
The following update-group example updates the description and precedence for MyGroup.

```
aws cognito-idp update-group \
    --user-pool-id {{us-west-2_aaaaaaaaa}} \
    --group-name {{MyGroup}} \
    --description {{"New description"}} \
    --precedence {{2}}
```
Output:

```
{
    "Group": {
        "GroupName": "MyGroup",
        "UserPoolId": "us-west-2_aaaaaaaaa",
        "Description": "New description",
        "RoleArn": "arn:aws:iam::123456789012:role/MyRole",
        "Precedence": 2,
        "LastModifiedDate": 1548800862.812,
        "CreationDate": 1548097827.125
    }
}
```
For more information, see [Adding groups to a user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-user-groups.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [UpdateGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/update-group.html) in *AWS CLI Command Reference*.
