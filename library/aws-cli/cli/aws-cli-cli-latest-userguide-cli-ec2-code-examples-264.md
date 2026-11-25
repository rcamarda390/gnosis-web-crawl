---
title: "Amazon EC2 examples using AWS CLI: modify-instance-event-start-time"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: modify-instance-event-start-time."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-263.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-265.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: modify-instance-event-start-time.

## modify-instance-event-start-time

<a name="ec2_ModifyInstanceEventStartTime_cli_topic"></a>

The following code example shows how to use modify-instance-event-start-time.

AWS CLI
To modify the event start time for an instance
The following modify-instance-event-start-time example modifies the event start time for the specified instance. Specify the event ID by using the --instance-event-id parameter. Specify the new date and time by using the --not-before parameter.

```
aws ec2 modify-instance-event-start-time \
    --instance-id {{i-1234567890abcdef0}} \
    --instance-event-id {{instance-event-0abcdef1234567890}} \
    --not-before {{2019-03-25T10:00:00.000}}
```
Output:

```
{
    "Event": {
        "InstanceEventId": "instance-event-0abcdef1234567890",
        "Code": "system-reboot",
        "Description": "scheduled reboot",
        "NotAfter": "2019-03-25T12:00:00.000Z",
        "NotBefore": "2019-03-25T10:00:00.000Z",
        "NotBeforeDeadline": "2019-04-22T21:00:00.000Z"
    }
}
```
For more information, see [Reschedule a scheduled event for an EC2 instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/reschedule-event.html) in the *Amazon EC2 User Guide*.
+  For API details, see [ModifyInstanceEventStartTime](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-instance-event-start-time.html) in *AWS CLI Command Reference*.

## modify-instance-event-window

<a name="ec2_ModifyInstanceEventWindow_cli_topic"></a>

The following code example shows how to use modify-instance-event-window.

AWS CLI
Example 1: To modify the time range of an event window
The following modify-instance-event-window example modifies the time range of an event window. Specify the time-range parameter to modify the time range. You can't also specify the cron-expression parameter.

```
aws ec2 modify-instance-event-window \
    --instance-event-window-id {{iew-0abcdef1234567890}} \
    --time-ranges {{StartWeekDay=monday,StartHour=2,EndWeekDay=wednesday,EndHour=8}}
```
Output:

```
{
    "InstanceEventWindow": {
        "InstanceEventWindowId": "iew-0abcdef1234567890",
        "TimeRanges": [
            {
                "StartWeekDay": "monday",
                "StartHour": 2,
                "EndWeekDay": "wednesday",
                "EndHour": 8
            }
        ],
        "Name": "myEventWindowName",
        "AssociationTarget": {
            "InstanceIds": [
                "i-0abcdef1234567890",
                "i-0be35f9acb8ba01f0"
            ],
            "Tags": [],
            "DedicatedHostIds": []
        },
        "State": "creating",
        "Tags": [
            {
                "Key": "K1",
                "Value": "V1"
            }
        ]
    }
}
```
For more information about event window constraints, see [Create custom event windows for scheduled events that affect your Amazon EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/event-windows.html#event-windows-considerations) in the *Amazon EC2 User Guide*.
Example 2: To modify a set of time ranges for an event window
The following modify-instance-event-window example modifies the time range of an event window. Specify the time-range parameter to modify the time range. You can't also specify the cron-expression parameter.
