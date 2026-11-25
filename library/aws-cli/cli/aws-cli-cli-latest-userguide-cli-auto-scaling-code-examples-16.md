---
title: "Auto Scaling examples using AWS CLI: describe-auto-scaling-instances (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_auto-scaling_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Auto Scaling examples using AWS CLI: describe-auto-scaling-instances (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples-15.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples-17.md
---

# Auto Scaling examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_auto-scaling_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Auto Scaling examples using AWS CLI: describe-auto-scaling-instances (cont. 1).

## describe-auto-scaling-instances (cont. 1)

```
{
    "AutoScalingInstances": [
        {
            "InstanceId": "i-06905f55584de02da",
            "InstanceType": "t2.micro",
            "AutoScalingGroupName": "my-asg",
            "AvailabilityZone": "us-west-2b",
            "LifecycleState": "InService",
            "HealthStatus": "HEALTHY",
            "ProtectedFromScaleIn": false,
            "LaunchTemplate": {
                "LaunchTemplateId": "lt-1234567890abcde12",
                "LaunchTemplateName": "my-launch-template",
                "Version": "1"
            }
        }
    ],
    "NextToken": "Z3M3LMPEXAMPLE"
}
```
If the output includes a NextToken field, there are more instances. To get the additional instances, use the value of this field with the --starting-token option in a subsequent call as follows.

```
aws autoscaling describe-auto-scaling-instances \
    --starting-token {{Z3M3LMPEXAMPLE}}
```
See example 1 for sample output.
Example 3: To describe instances that use launch configurations
The following describe-auto-scaling-instances example uses the --query option to describe instances that use launch configurations.

```
aws autoscaling describe-auto-scaling-instances \
    --query '{{AutoScalingInstances[?LaunchConfigurationName!=`null`]}}'
```
Output:

```
[
    {
        "InstanceId": "i-088c57934a6449037",
        "InstanceType": "t2.micro",
        "AutoScalingGroupName": "my-asg",
        "AvailabilityZone": "us-west-2c",
        "LifecycleState": "InService",
        "HealthStatus": "HEALTHY",
        "LaunchConfigurationName": "my-lc",
        "ProtectedFromScaleIn": false
    }
]
```
For more information, see [Filter AWS CLI output](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-filter.md) in the *AWS Command Line Interface User Guide*.
+  For API details, see [DescribeAutoScalingInstances](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/autoscaling/describe-auto-scaling-instances.html) in *AWS CLI Command Reference*.

## describe-auto-scaling-notification-types

<a name="auto-scaling_DescribeAutoScalingNotificationTypes_cli_topic"></a>

The following code example shows how to use describe-auto-scaling-notification-types.

AWS CLI
To describe the available notification types
The following describe-auto-scaling-notification-types example describes the available notification types.

```
aws autoscaling describe-auto-scaling-notification-types
```
Output:

```
{
    "AutoScalingNotificationTypes": [
        "autoscaling:EC2_INSTANCE_LAUNCH",
        "autoscaling:EC2_INSTANCE_LAUNCH_ERROR",
        "autoscaling:EC2_INSTANCE_TERMINATE",
        "autoscaling:EC2_INSTANCE_TERMINATE_ERROR",
        "autoscaling:TEST_NOTIFICATION"
    ]
}
```
For more information, see [Getting Amazon SNS notifications when your Auto Scaling group scales](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ASGettingNotifications.html) in the *Amazon EC2 Auto Scaling User Guide*.
+  For API details, see [DescribeAutoScalingNotificationTypes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/autoscaling/describe-auto-scaling-notification-types.html) in *AWS CLI Command Reference*.

## describe-instance-refreshes

<a name="auto-scaling_DescribeInstanceRefreshes_cli_topic"></a>

The following code example shows how to use describe-instance-refreshes.

AWS CLI
To describe instance refreshes
The following describe-instance-refreshes example returns a description of all instance refresh requests for the specified Auto Scaling group, including the status message and (if available) the status reason.

```
aws autoscaling describe-instance-refreshes \
    --auto-scaling-group-name {{my-asg}}
```
Output:
