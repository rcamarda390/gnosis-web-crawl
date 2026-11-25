---
title: "Amazon EC2 examples using AWS CLI: describe-instance-event-notification-attributes"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: describe-instance-event-notification-attributes."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-126.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-128.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: describe-instance-event-notification-attributes.

## describe-instance-event-notification-attributes

<a name="ec2_DescribeInstanceEventNotificationAttributes_cli_topic"></a>

The following code example shows how to use describe-instance-event-notification-attributes.

AWS CLI
To describe the tags for scheduled event notifications
The following describe-instance-event-notification-attributes example describes the tags to appear in scheduled event notifications.

```
aws ec2 describe-instance-event-notification-attributes
```
Output:

```
{
    "InstanceTagAttribute": {
        "InstanceTagKeys": [],
        "IncludeAllTagsOfInstance": true
    }
}
```
For more information, see [Scheduled events for Amazon EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/monitoring-instances-status-check_sched.html) in the *Amazon EC2 User Guide*.
+  For API details, see [DescribeInstanceEventNotificationAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-instance-event-notification-attributes.html) in *AWS CLI Command Reference*.

## describe-instance-event-windows

<a name="ec2_DescribeInstanceEventWindows_cli_topic"></a>

The following code example shows how to use describe-instance-event-windows.

AWS CLI
Example 1: To describe all event windows
The following describe-instance-event-windows example describes all event windows.

```
aws ec2 describe-instance-event-windows
```
Output:

```
{
    "InstanceEventWindows": [
        {
            "InstanceEventWindowId": "iew-0abcdef1234567890",
            "Name": "myEventWindowName",
            "CronExpression": "* 21-23 * * 2,3",
            "AssociationTarget": {
                "InstanceIds": [
                    "i-1234567890abcdef0",
                    "i-0598c7d356eba48d7"
                ],
                "Tags": [],
                "DedicatedHostIds": []
            },
            "State": "active",
            "Tags": []
        }
    ],
    "NextToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
Example 2: To describe a specific event window
The following describe-instance-event-windows example describes a specific event by using the instance-event-window parameter to describe a specific event window.

```
aws ec2 describe-instance-event-windows \
    --instance-event-window-ids {{iew-0abcdef1234567890}}
```
Output:

## describe-instance-event-windows (cont. 1)

```
{
    "InstanceEventWindows": [
        {
            "InstanceEventWindowId": "iew-0abcdef1234567890",
            "Name": "myEventWindowName",
            "CronExpression": "* 21-23 * * 2,3",
            "AssociationTarget": {
                "InstanceIds": [
                    "i-1234567890abcdef0",
                    "i-0598c7d356eba48d7"
                ],
                "Tags": [],
                "DedicatedHostIds": []
            },
            "State": "active",
            "Tags": []
        }
    ]
}
```
Example 3: To describe event windows that match one or more filters
The following describe-instance-event-windows example describes event windows that match one or more filters using the filter parameter. The instance-id filter is used to describe all of the event windows that are associated with the specified instance. When a filter is used, it performs a direct match. However, the instance-id filter is different. If there is no direct match to the instance ID, then it falls back to indirect associations with the event window, such as the tags of the instance or Dedicated Host ID (if the instance is a Dedicated Host).

```
aws ec2 describe-instance-event-windows \
    --filters {{Name=instance-id,Values=i-1234567890abcdef0}} \
    --max-results {{100}} \
    --next-token {{<next-token-value>}}
```
Output:
