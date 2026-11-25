---
title: "Auto Scaling examples using AWS CLI: exit-standby"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_auto-scaling_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Auto Scaling examples using AWS CLI: exit-standby."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples-31.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples-33.md
---

# Auto Scaling examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_auto-scaling_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Auto Scaling examples using AWS CLI: exit-standby.

## exit-standby

<a name="auto-scaling_ExitStandby_cli_topic"></a>

The following code example shows how to use exit-standby.

AWS CLI
To move instances out of standby mode
The following exit-standby example moves the specified instance out of standby mode.

```
aws autoscaling exit-standby \
    --instance-ids {{i-061c63c5eb45f0416}} \
    --auto-scaling-group-name {{my-asg}}
```
Output:

```
{
    "Activities": [
        {
            "ActivityId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "AutoScalingGroupName": "my-asg",
            "Description": "Moving EC2 instance out of Standby: i-061c63c5eb45f0416",
            "Cause": "At 2020-10-31T20:32:50Z instance i-061c63c5eb45f0416 was moved out of standby in response to a user request, increasing the capacity from 0 to 1.",
            "StartTime": "2020-10-31T20:32:50.222Z",
            "StatusCode": "PreInService",
            "Progress": 30,
            "Details": "{\"Subnet ID\":\"subnet-6194ea3b\",\"Availability Zone\":\"us-west-2c\"}"
        }
    ]
}
```
For more information, see [Temporarily removing instances from your Auto Scaling group](https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-enter-exit-standby.html) in the *Amazon EC2 Auto Scaling User Guide*.
+  For API details, see [ExitStandby](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/autoscaling/exit-standby.html) in *AWS CLI Command Reference*.

## put-lifecycle-hook

<a name="auto-scaling_PutLifecycleHook_cli_topic"></a>

The following code example shows how to use put-lifecycle-hook.

AWS CLI
Example 1: To create a lifecycle hook
The following put-lifecycle-hook example creates a lifecycle hook that will invoke on any newly launched instances, with a timeout of 4800 seconds. This is useful for keeping the instances in a wait state until the user data scripts have finished, or for invoking an AWS Lambda function using EventBridge.

```
aws autoscaling put-lifecycle-hook \
    --auto-scaling-group-name {{my-asg}} \
    --lifecycle-hook-name {{my-launch-hook}} \
    --lifecycle-transition {{autoscaling:EC2_INSTANCE_LAUNCHING}} \
    --heartbeat-timeout {{4800}}
```
This command produces no output. If a lifecycle hook with the same name already exists, it will be overwritten by the new lifecycle hook.
For more information, see [Amazon EC2 Auto Scaling lifecycle hooks](https://docs.aws.amazon.com/autoscaling/ec2/userguide/lifecycle-hooks.html) in the *Amazon EC2 Auto Scaling User Guide*.
Example 2: To send an Amazon SNS email message to notify you of instance state transitions
The following put-lifecycle-hook example creates a lifecycle hook with the Amazon SNS topic and IAM role to use to receive notification at instance launch.
