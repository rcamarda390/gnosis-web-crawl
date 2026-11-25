---
title: "Auto Scaling examples using AWS CLI: set-instance-health"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_auto-scaling_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Auto Scaling examples using AWS CLI: set-instance-health."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples-35.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples-37.md
---

# Auto Scaling examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_auto-scaling_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Auto Scaling examples using AWS CLI: set-instance-health.

## set-instance-health

<a name="auto-scaling_SetInstanceHealth_cli_topic"></a>

The following code example shows how to use set-instance-health.

AWS CLI
To set the health status of an instance
The following set-instance-health example sets the health status of the specified instance to Unhealthy.

```
aws autoscaling set-instance-health \
    --instance-id {{i-061c63c5eb45f0416}} \
    --health-status {{Unhealthy}}
```
This command produces no output.
For more information, see [Set up a custom health check for your Auto Scaling group](https://docs.aws.amazon.com/autoscaling/ec2/userguide/set-up-a-custom-health-check.html) in the *Amazon EC2 Auto Scaling User Guide*.
+  For API details, see [SetInstanceHealth](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/autoscaling/set-instance-health.html) in *AWS CLI Command Reference*.

## set-instance-protection

<a name="auto-scaling_SetInstanceProtection_cli_topic"></a>

The following code example shows how to use set-instance-protection.

AWS CLI
Example 1: To enable the instance protection setting for an instance
The following set-instance-protection example enables instance protection for the specified instance.

```
aws autoscaling set-instance-protection \
    --instance-ids {{i-061c63c5eb45f0416}} \
    --auto-scaling-group-name {{my-asg}} \
    --protected-from-scale-in
```
This command produces no output.
For more information, see [Use instance scale-in protection to control instance termination](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-instance-protection.html) in the *Amazon EC2 Auto Scaling User Guide*.
Example 2: To disable the instance protection setting for an instance
The following set-instance-protection example disables instance protection for the specified instance.

```
aws autoscaling set-instance-protection \
    --instance-ids {{i-061c63c5eb45f0416}} \
    --auto-scaling-group-name {{my-asg}} \
    --no-protected-from-scale-in
```
This command produces no output.
For more information, see [Use instance scale-in protection to control instance termination](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-instance-protection.html) in the *Amazon EC2 Auto Scaling User Guide*.
+  For API details, see [SetInstanceProtection](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/autoscaling/set-instance-protection.html) in *AWS CLI Command Reference*.

## start-instance-refresh

<a name="auto-scaling_StartInstanceRefresh_cli_topic"></a>

The following code example shows how to use start-instance-refresh.

AWS CLI
Example 1: To start an instance refresh using command line parameters
The following start-instance-refresh example starts an instance refresh using command line arguments. The optional preferences parameter specifies an InstanceWarmup of 60 seconds and a MinHealthyPercentage of 50 percent.

```
aws autoscaling start-instance-refresh \
    --auto-scaling-group-name {{my-asg}} \
    --preferences '{{{"InstanceWarmup": 60, "MinHealthyPercentage": 50}}}'
```
Output:

```
{
    "InstanceRefreshId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Start an instance refresh](https://docs.aws.amazon.com/en_us/autoscaling/ec2/userguide/start-instance-refresh.html) in the *Amazon EC2 Auto Scaling User Guide*.
Example 2: To start an instance refresh using a JSON file
The following start-instance-refresh example starts an instance refresh using a JSON file. You can specify the Auto Scaling group and define your desired configuration and preferences in a JSON file, as shown in the following example.

```
aws autoscaling start-instance-refresh \
    --cli-input-json {{file://config.json}}
```
Contents of config.json:

```
{
    "AutoScalingGroupName": "my-asg",
    "DesiredConfiguration": {
        "LaunchTemplate": {
            "LaunchTemplateId": "lt-068f72b729example",
            "Version": "$Default"
        }
    },
    "Preferences": {
        "InstanceWarmup": 60,
        "MinHealthyPercentage": 50,
        "AutoRollback": true,
        "ScaleInProtectedInstances": "Ignore",
        "StandbyInstances": "Terminate"
    }
}
```
Output:
