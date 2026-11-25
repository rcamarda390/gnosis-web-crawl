---
title: "AWS CodeStar Notifications examples using AWS CLI: list-notification-rules"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codestar-notifications_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS CodeStar Notifications examples using AWS CLI: list-notification-rules."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codestar-notifications-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codestar-notifications-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codestar-notifications-code-examples-4.md
---

# AWS CodeStar Notifications examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codestar-notifications_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS CodeStar Notifications examples using AWS CLI: list-notification-rules.

## list-notification-rules

<a name="codestar-notifications_ListNotificationRules_cli_topic"></a>

The following code example shows how to use list-notification-rules.

AWS CLI
To retrieve a list of notification rules
The following list-notification-rules example retrieves a list of all notification rules in the current AWS Region.

```
aws codestar-notifications list-notification-rules
```
Output:

```
{
    "NotificationRules": [
        {
            "Id": "dc82df7a-EXAMPLE",
            "Arn": "arn:aws:codestar-notifications:us-west-2:123456789012:notificationrule/dc82df7a-EXAMPLE"
        },
        {
            "Id": "8d1f0983-EXAMPLE",
            "Arn": "arn:aws:codestar-notifications:us-west-2:123456789012:notificationrule/8d1f0983-EXAMPLE"
        }
    ]
}
```
For more information, see [View Notification Rules](https://docs.aws.amazon.com/codestar-notifications/latest/userguide/notification-rule-view.html) in the *AWS Developer Tools Console User Guide*.
+  For API details, see [ListNotificationRules](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codestar-notifications/list-notification-rules.html) in *AWS CLI Command Reference*.

## list-tags-for-resource

<a name="codestar-notifications_ListTagsForResource_cli_topic"></a>

The following code example shows how to use list-tags-for-resource.

AWS CLI
To get a list of tags attached to a notification rule
The following list-tags-for-resource example retrieves a list of all tags attached to the specified notification rule. In this example, the notification rule currently has no tags associated with it.

```
aws codestar-notifications list-tags-for-resource \
    --arn {{arn:aws:codestar-notifications:us-west-2:123456789012:notificationrule/fe1efd35-EXAMPLE}}
```
Output:

```
{
    "Tags": {}
}
```
For more information, see [Create a Notification Rule](https://docs.aws.amazon.com/codestar-notifications/latest/userguide/notification-rule-create.html) in the *AWS Developer Tools Console User Guide*.
+  For API details, see [ListTagsForResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codestar-notifications/list-tags-for-resource.html) in *AWS CLI Command Reference*.

## list-targets

<a name="codestar-notifications_ListTargets_cli_topic"></a>

The following code example shows how to use list-targets.

AWS CLI
To retrieve a list of notification rule targets
The following list-targets example retrieves a list of all notification rule targets in the current AWS Region.

```
aws codestar-notifications list-targets
```
Output:

```
{
    "Targets": [
        {
            "TargetAddress": "arn:aws:sns:us-west-2:123456789012:MySNSTopicForNotificationRules",
            "TargetType": "SNS",
            "TargetStatus": "ACTIVE"
        },
        {
            "TargetAddress": "arn:aws:sns:us-west-2:123456789012:MySNSTopicForNotificationsAboutMyDemoRepo",
            "TargetType": "SNS",
            "TargetStatus": "ACTIVE"
        }
    ]
}
```
For more information, see [View Notification Rule Targets](https://docs.aws.amazon.com/codestar-notifications/latest/userguide/notification-target-view.html) in the *AWS Developer Tools Console User Guide*.
+  For API details, see [ListTargets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codestar-notifications/list-targets.html) in *AWS CLI Command Reference*.
