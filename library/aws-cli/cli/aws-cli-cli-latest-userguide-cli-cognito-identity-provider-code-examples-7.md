---
title: "Amazon Cognito Identity Provider examples using AWS CLI: admin-list-user-auth-events"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Cognito Identity Provider examples using AWS CLI: admin-list-user-auth-events."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-8.md
---

# Amazon Cognito Identity Provider examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Cognito Identity Provider examples using AWS CLI: admin-list-user-auth-events.

## admin-list-user-auth-events

<a name="cognito-identity-provider_AdminListUserAuthEvents_cli_topic"></a>

The following code example shows how to use admin-list-user-auth-events.

AWS CLI
To list authorization events for a user
The following admin-list-user-auth-events example lists the most recent user activity log event for the user diego.

```
aws cognito-idp admin-list-user-auth-events \
    --user-pool-id {{us-west-2_ywDJHlIfU}} \
    --username {{brcotter+050123}} \
    --max-results {{1}}
```
Output:

```
{
    "AuthEvents": [
        {
            "EventId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "EventType": "SignIn",
            "CreationDate": 1726694203.495,
            "EventResponse": "InProgress",
            "EventRisk": {
                "RiskDecision": "AccountTakeover",
                "RiskLevel": "Medium",
                "CompromisedCredentialsDetected": false
            },
            "ChallengeResponses": [
                {
                    "ChallengeName": "Password",
                    "ChallengeResponse": "Success"
                }
            ],
            "EventContextData": {
                "IpAddress": "192.0.2.1",
                "City": "Seattle",
                "Country": "United States"
            }
        }
    ],
    "NextToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222#2024-09-18T21:16:43.495Z"
}
```
For more information, see [Viewing and exporting user event history](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pool-settings-adaptive-authentication.html#user-pool-settings-adaptive-authentication-event-user-history) in the *Amazon Cognito Developer Guide*.
+  For API details, see [AdminListUserAuthEvents](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/admin-list-user-auth-events.html) in *AWS CLI Command Reference*.

## admin-remove-user-from-group

<a name="cognito-identity-provider_AdminRemoveUserFromGroup_cli_topic"></a>

The following code example shows how to use admin-remove-user-from-group.

AWS CLI
To remove a user from a group
The following admin-remove-user-from-group example removes jane@example.com from SampleGroup.

```
aws cognito-idp admin-remove-user-from-group \
    --user-pool-id {{us-west-2_aaaaaaaaa}} \
    --username {{jane@example.com}} \
    --group-name {{SampleGroup}}
```
This command produces no output.
For more information, see [Adding groups to a user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-user-groups.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [AdminRemoveUserFromGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/admin-remove-user-from-group.html) in *AWS CLI Command Reference*.

## admin-reset-user-password

<a name="cognito-identity-provider_AdminResetUserPassword_cli_topic"></a>

The following code example shows how to use admin-reset-user-password.

AWS CLI
To reset a user password
The following admin-reset-user-password example resets the password for diego@example.com.

```
aws cognito-idp admin-reset-user-password \
    --user-pool-id {{us-west-2_aaaaaaaaa}} \
    --username {{diego@example.com}}
```
This command produces no output.
For more information, see [Passwords, account recovery, and password policies](https://docs.aws.amazon.com/cognito/latest/developerguide/managing-users-passwords.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [AdminResetUserPassword](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/admin-reset-user-password.html) in *AWS CLI Command Reference*.
