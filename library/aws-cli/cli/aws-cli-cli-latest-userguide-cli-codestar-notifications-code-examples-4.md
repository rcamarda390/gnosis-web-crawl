---
title: "AWS CodeStar Notifications examples using AWS CLI: subscribe"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codestar-notifications_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS CodeStar Notifications examples using AWS CLI: subscribe."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codestar-notifications-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codestar-notifications-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codestar-notifications-code-examples-5.md
---

# AWS CodeStar Notifications examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codestar-notifications_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS CodeStar Notifications examples using AWS CLI: subscribe.

## subscribe

<a name="codestar-notifications_Subscribe_cli_topic"></a>

The following code example shows how to use subscribe.

AWS CLI
To add a target to a notification rule
The following subscribe example adds an Amazon SNS topic as a target for the specified notification rule.

```
aws codestar-notifications subscribe \
    --arn {{arn:aws:codestar-notifications:us-west-2:123456789012:notificationrule/dc82df7a-EXAMPLE}} \
    --target {{TargetType=SNS,TargetAddress=arn:aws:sns:us-west-2:123456789012:MyNotificationTopic}}
```
Output:

```
{
    "Arn": "arn:aws:codestar-notifications:us-west-2:123456789012:notificationrule/dc82df7a-EXAMPLE"
}
```
For more information, see [Add or Remove an Amazon SNS Topic as a Target for a Notification Rule](https://docs.aws.amazon.com/codestar-notifications/latest/userguide/notification-target-change-rule.html) in the *AWS Developer Tools Console User Guide*.
+  For API details, see [Subscribe](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codestar-notifications/subscribe.html) in *AWS CLI Command Reference*.

## tag-resource

<a name="codestar-notifications_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To add a tag to a notification rule
The following tag-resource example adds a tag with the key name of Team and the value of Li_Juan to the specified notification rule.

```
aws codestar-notifications tag-resource \
    --arn {{arn:aws:codestar-notifications:us-west-2:123456789012:notificationrule/fe1efd35-EXAMPLE}} \
    --tags {{Team=Li_Juan}}
```
Output:

```
{
    "Tags": {
        "Team": "Li_Juan"
    }
}
```
For more information, see [Create a Notification Rule](https://docs.aws.amazon.com/codestar-notifications/latest/userguide/notification-rule-create.html) in the *AWS Developer Tools Console User Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codestar-notifications/tag-resource.html) in *AWS CLI Command Reference*.

## unsubscribe

<a name="codestar-notifications_Unsubscribe_cli_topic"></a>

The following code example shows how to use unsubscribe.

AWS CLI
To remove a target from a notification rule
The following unsubscribe example removes an Amazon SNS topic as a target from the specified notification rule.

```
aws codestar-notifications unsubscribe \
    --arn {{arn:aws:codestar-notifications:us-west-2:123456789012:notificationrule/dc82df7a-EXAMPLE}} \
    --target-address {{TargetType=SNS,TargetAddress=arn:aws:sns:us-west-2:123456789012:MyNotificationTopic}}
```
Output:

```
{
    "Arn": "arn:aws:codestar-notifications:us-west-2:123456789012:notificationrule/dc82df7a-EXAMPLE"
}
```
For more information, see [Add or Remove an Amazon SNS Topic as a Target for a Notification Rule](https://docs.aws.amazon.com/codestar-notifications/latest/userguide/notification-target-change-rule.html) in the *AWS Developer Tools Console User Guide*.
+  For API details, see [Unsubscribe](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codestar-notifications/unsubscribe.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="codestar-notifications_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove a tag from a notification rule
The following untag-resource example removes the tag with the key name Team from the specified notification rule.

```
aws codestar-notifications untag-resource \
    --arn {{arn:aws:codestar-notifications:us-west-2:123456789012:notificationrule/fe1efd35-EXAMPLE}} \
    --tag-keys {{Team}}
```
This command produces no output.
For more information, see [Edit a Notification Rule](https://docs.aws.amazon.com/codestar-notifications/latest/userguide/notification-rule-edit.html) in the *AWS Developer Tools Console User Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codestar-notifications/untag-resource.html) in *AWS CLI Command Reference*.
