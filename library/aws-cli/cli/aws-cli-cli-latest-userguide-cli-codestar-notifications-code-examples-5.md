---
title: "AWS CodeStar Notifications examples using AWS CLI: update-notification-rule"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codestar-notifications_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS CodeStar Notifications examples using AWS CLI: update-notification-rule."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codestar-notifications-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codestar-notifications-code-examples-4.md
---

# AWS CodeStar Notifications examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codestar-notifications_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS CodeStar Notifications examples using AWS CLI: update-notification-rule.

## update-notification-rule

<a name="codestar-notifications_UpdateNotificationRule_cli_topic"></a>

The following code example shows how to use update-notification-rule.

AWS CLI
To update a notification rule
The following update-notification-rule example updates a notification rule named MyNotificationRule in the AWS account 123456789012 using a JSON file named update.json.

```
aws codestar-notifications update-notification-rule \
    --cli-input-json {{file://update.json}}
```
Contents of update.json:

```
{
    "Arn": "arn:aws:codestar-notifications:us-west-2:123456789012:notificationrule/dc82df7a-EXAMPLE",
    "Name": "MyUpdatedNotificationRule",
    "EventTypeIds": [
        "codecommit-repository-branches-and-tags-created"
    ],
    "Targets": [
        {
            "TargetType": "SNS",
            "TargetAddress": "arn:aws:sns:us-west-2:123456789012:MyNotificationTopic"
        }
    ],
    "Status": "ENABLED",
    "DetailType": "FULL"
}
```
This command produces no output.
For more information, see [Edit a notification rule](https://docs.aws.amazon.com/dtconsole/latest/userguide/notification-rule-edit.html) in the *AWS Developer Tools Console User Guide*.
+  For API details, see [UpdateNotificationRule](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codestar-notifications/update-notification-rule.html) in *AWS CLI Command Reference*.
