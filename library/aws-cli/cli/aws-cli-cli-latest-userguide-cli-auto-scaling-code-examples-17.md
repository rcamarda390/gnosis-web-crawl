---
title: "Auto Scaling examples using AWS CLI: describe-instance-refreshes (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_auto-scaling_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Auto Scaling examples using AWS CLI: describe-instance-refreshes (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples-16.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples-18.md
---

# Auto Scaling examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_auto-scaling_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Auto Scaling examples using AWS CLI: describe-instance-refreshes (cont. 1).

## describe-instance-refreshes (cont. 1)

```
{
    "InstanceRefreshes": [
        {
            "InstanceRefreshId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "AutoScalingGroupName": "my-asg",
            "Status": "InProgress",
            "StatusReason": "Waiting for instances to warm up before continuing. For example: 0e69cc3f05f825f4f is warming up.",
            "EndTime": "2023-03-23T16:42:55Z",
            "PercentageComplete": 0,
            "InstancesToUpdate": 0,
            "Preferences": {
                "MinHealthyPercentage": 100,
                "InstanceWarmup": 300,
                "CheckpointPercentages": [
                    50
                ],
                "CheckpointDelay": 3600,
                "SkipMatching": false,
                "AutoRollback": true,
                "ScaleInProtectedInstances": "Ignore",
                "StandbyInstances": "Ignore"
            }
        },
        {
            "InstanceRefreshId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "AutoScalingGroupName": "my-asg",
            "Status": "Successful",
            "EndTime": "2022-06-02T16:53:37Z",
            "PercentageComplete": 100,
            "InstancesToUpdate": 0,
            "Preferences": {
                "MinHealthyPercentage": 90,
                "InstanceWarmup": 300,
                "SkipMatching": true,
                "AutoRollback": true,
                "ScaleInProtectedInstances": "Ignore",
                "StandbyInstances": "Ignore"
            }
        }
    ]
}
```
For more information, see [Check the status of an instance refresh](https://docs.aws.amazon.com/en_us/autoscaling/ec2/userguide/check-status-instance-refresh.html) in the *Amazon EC2 Auto Scaling User Guide*.
+  For API details, see [DescribeInstanceRefreshes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/autoscaling/describe-instance-refreshes.html) in *AWS CLI Command Reference*.

## describe-launch-configurations

<a name="auto-scaling_DescribeLaunchConfigurations_cli_topic"></a>

The following code example shows how to use describe-launch-configurations.

AWS CLI
Example 1: To describe the specified launch configuration
The following describe-launch-configurations example describes the specified launch configuration.

```
aws autoscaling describe-launch-configurations \
    --launch-configuration-names {{my-launch-config}}
```
Output:
