---
title: "Auto Scaling examples using AWS CLI: describe-scaling-activities (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_auto-scaling_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Auto Scaling examples using AWS CLI: describe-scaling-activities (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples-24.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples-26.md
---

# Auto Scaling examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_auto-scaling_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Auto Scaling examples using AWS CLI: describe-scaling-activities (cont. 2).

## describe-scaling-activities (cont. 2)

```
{
    "Activities": [
        {
            "ActivityId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "Description": "Launching a new EC2 instance: i-0d44425630326060f",
            "AutoScalingGroupName": "my-asg",
            "Cause": "At 2020-10-30T19:35:51Z a user request update of AutoScalingGroup constraints to min: 0, max: 16, desired: 16 changing the desired capacity from 0 to 16.  At 2020-10-30T19:36:07Z an instance was started in response to a difference between desired and actual capacity, increasing the capacity from 0 to 16.",
            "StartTime": "2020-10-30T19:36:09.766Z",
            "EndTime": "2020-10-30T19:36:41Z",
            "StatusCode": "Successful",
            "Progress": 100,
            "Details": "{\"Subnet ID\":\"subnet-5ea0c127\",\"Availability Zone\":\"us-west-2b\"}"
        }
    ]
}
```
If the output includes a NextToken field, there are more activities. To get the additional activities, use the value of this field with the --starting-token option in a subsequent call as follows.

```
aws autoscaling describe-scaling-activities \
    --starting-token {{Z3M3LMPEXAMPLE}}
```
For more information, see [Verify a scaling activity for an Auto Scaling group](https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-verify-scaling-activity.html) in the *Amazon EC2 Auto Scaling User Guide*.
+  For API details, see [DescribeScalingActivities](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/autoscaling/describe-scaling-activities.html) in *AWS CLI Command Reference*.

## describe-scaling-process-types

<a name="auto-scaling_DescribeScalingProcessTypes_cli_topic"></a>

The following code example shows how to use describe-scaling-process-types.

AWS CLI
To describe the available process types
The following describe-scaling-process-types example describes the available process types.

```
aws autoscaling describe-scaling-process-types
```
Output:

```
{
    "Processes": [
        {
            "ProcessName": "AZRebalance"
        },
        {
            "ProcessName": "AddToLoadBalancer"
        },
        {
            "ProcessName": "AlarmNotification"
        },
        {
            "ProcessName": "HealthCheck"
        },
        {
            "ProcessName": "InstanceRefresh"
        },
        {
            "ProcessName": "Launch"
        },
        {
            "ProcessName": "ReplaceUnhealthy"
        },
        {
            "ProcessName": "ScheduledActions"
        },
        {
            "ProcessName": "Terminate"
        }
    ]
}
```
For more information, see [Suspending and resuming scaling processes](https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-suspend-resume-processes.html) in the *Amazon EC2 Auto Scaling User Guide*.
+  For API details, see [DescribeScalingProcessTypes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/autoscaling/describe-scaling-process-types.html) in *AWS CLI Command Reference*.
