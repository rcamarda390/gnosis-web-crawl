---
title: "Auto Scaling examples using AWS CLI: enable-metrics-collection"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_auto-scaling_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Auto Scaling examples using AWS CLI: enable-metrics-collection."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples-30.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-auto-scaling-code-examples-32.md
---

# Auto Scaling examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_auto-scaling_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Auto Scaling examples using AWS CLI: enable-metrics-collection.

## enable-metrics-collection

<a name="auto-scaling_EnableMetricsCollection_cli_topic"></a>

The following code example shows how to use enable-metrics-collection.

AWS CLI
Example 1: To enable metrics collection for an Auto Scaling group
The following enable-metrics-collection example enables data collection for the specified Auto Scaling group.

```
aws autoscaling enable-metrics-collection \
    --auto-scaling-group-name {{my-asg}} \
    --granularity {{"1Minute"}}
```
This command produces no output.
For more information, see [Monitoring CloudWatch metrics for your Auto Scaling groups and instances](https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-instance-monitoring.html) in the *Amazon EC2 Auto Scaling User Guide*.
Example 2: To collect data for the specified metric for an Auto Scaling group
The following enable-metrics-collection example collects data for the GroupDesiredCapacity metric for the specified Auto Scaling group by using the --metrics option.

```
aws autoscaling enable-metrics-collection \
    --auto-scaling-group-name {{my-asg}} \
    --metrics {{GroupDesiredCapacity}} \
    --granularity {{"1Minute"}}
```
This command produces no output.
For more information, see [Monitoring CloudWatch metrics for your Auto Scaling groups and instances](https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-instance-monitoring.html) in the *Amazon EC2 Auto Scaling User Guide*.
+  For API details, see [EnableMetricsCollection](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/autoscaling/enable-metrics-collection.html) in *AWS CLI Command Reference*.

## enter-standby

<a name="auto-scaling_EnterStandby_cli_topic"></a>

The following code example shows how to use enter-standby.

AWS CLI
To move instances into standby mode
The following enter-standby example puts the specified instance into standby mode. This is useful for updating or troubleshooting an instance that is currently in service.

```
aws autoscaling enter-standby \
    --instance-ids {{i-061c63c5eb45f0416}} \
    --auto-scaling-group-name {{my-asg}} \
    --should-decrement-desired-capacity
```
Output:

```
{
    "Activities": [
        {
            "ActivityId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "AutoScalingGroupName": "my-asg",
            "Description": "Moving EC2 instance to Standby: i-061c63c5eb45f0416",
            "Cause": "At 2020-10-31T20:31:00Z instance i-061c63c5eb45f0416 was moved to standby in response to a user request, shrinking the capacity from 1 to 0.",
            "StartTime": "2020-10-31T20:31:00.949Z",
            "StatusCode": "InProgress",
            "Progress": 50,
            "Details": "{\"Subnet ID\":\"subnet-6194ea3b\",\"Availability Zone\":\"us-west-2c\"}"
        }
    ]
}
```
For more information, see [Amazon EC2 Auto Scaling instance lifecycle](https://docs.aws.amazon.com/autoscaling/ec2/userguide/detach-instance-asg.html) in the *Amazon EC2 Auto Scaling User Guide*.
+  For API details, see [EnterStandby](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/autoscaling/enter-standby.html) in *AWS CLI Command Reference*.

## execute-policy

<a name="auto-scaling_ExecutePolicy_cli_topic"></a>

The following code example shows how to use execute-policy.

AWS CLI
To execute a scaling policy
The following execute-policy example executes the scaling policy named my-step-scale-out-policy for the specified Auto Scaling group.

```
aws autoscaling execute-policy \
    --auto-scaling-group-name {{my-asg}} \
    --policy-name  {{my-step-scale-out-policy}} \
    --metric-value {{95}} \
    --breach-threshold {{80}}
```
This command produces no output.
For more information, see [Step and simple scaling policies for Amazon EC2 Auto Scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-scaling-simple-step.html) in the *Amazon EC2 Auto Scaling User Guide*.
+  For API details, see [ExecutePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/autoscaling/execute-policy.html) in *AWS CLI Command Reference*.
