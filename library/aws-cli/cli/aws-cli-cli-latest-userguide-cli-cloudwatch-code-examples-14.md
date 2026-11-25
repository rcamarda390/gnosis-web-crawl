---
title: "CloudWatch examples using AWS CLI: put-metric-alarm"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudwatch_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudWatch examples using AWS CLI: put-metric-alarm."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudwatch-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudwatch-code-examples-13.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudwatch-code-examples-15.md
---

# CloudWatch examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudwatch_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudWatch examples using AWS CLI: put-metric-alarm.

## put-metric-alarm

<a name="cloudwatch_PutMetricAlarm_cli_topic"></a>

The following code example shows how to use put-metric-alarm.

AWS CLI
Example 1: To send an Amazon Simple Notification Service email message when CPU utilization exceeds 70 percent
The following put-metric-alarm example sends an Amazon Simple Notification Service email message when CPU utilization exceeds 70 percent.

```
aws cloudwatch put-metric-alarm \
    --alarm-name {{cpu-mon}} \
    --alarm-description {{"Alarm when CPU exceeds 70 percent"}} \
    --metric-name {{CPUUtilization}} \
    --namespace {{AWS/EC2}} \
    --statistic {{Average}} \
    --period {{300}} \
    --threshold {{70}} \
    --comparison-operator {{GreaterThanThreshold}} \
    --dimensions {{"Name=InstanceId,Value=i-12345678"}} \
    --evaluation-periods {{2}} \
    --alarm-actions {{arn:aws:sns:us-west-2:123456789012:MyTopic}} \
    --unit {{Percent}}
```
This command produces no output.
If an alarm with the same name already exists, it will be overwritten by the new alarm.
For more information, see [Create a CPU usage alarm](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/US_AlarmAtThresholdEC2.html) in the *Amazon CloudWatch User Guide*.
Example 2: To specify multiple dimensions
The following put-metric-alarm example illustrates how to specify multiple dimensions. Each dimension is specified as a Name/Value pair, with a comma between the name and the value. Multiple dimensions are separated by a space.

## put-metric-alarm (cont. 1)

```
aws cloudwatch put-metric-alarm \
    --alarm-name {{"Default_Test_Alarm3"}} \
    --alarm-description {{"The default example alarm"}} \
    --namespace {{"CW EXAMPLE METRICS"}} \
    --metric-name {{Default_Test}} \
    --statistic {{Average}} \
    --period {{60}} \
    --evaluation-periods {{3}} \
    --threshold {{50}} \
    --comparison-operator {{GreaterThanOrEqualToThreshold}} \
    --dimensions {{Name=key1,Value=value1}} {{Name=key2,Value=value2}}
```
This command produces no output.
For more information, see [Using Amazon CloudWatch alarms](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Alarms.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [PutMetricAlarm](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudwatch/put-metric-alarm.html) in *AWS CLI Command Reference*.

## put-metric-data

<a name="cloudwatch_PutMetricData_cli_topic"></a>

The following code example shows how to use put-metric-data.

AWS CLI
Example 1: To publish a custom metric to Amazon CloudWatch
The following put-metric-data example publishes a custom metric to Amazon CloudWatch.

```
aws cloudwatch put-metric-data \
    --namespace {{"Usage Metrics"}} \
    --metric-data {{file://metric.json}}
```
Contents of metric.json:

```
[
    {
        "MetricName": "New Posts",
        "Timestamp": "Wednesday, June 12, 2013 8:28:20 PM",
        "Value": 0.50,
        "Unit": "Count"
    }
]
```
This command produces no output.
For more information, see [Publish custom metrics (PutMetricData / EMF)](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/publishingMetrics.html) in the *Amazon CloudWatch User Guide*.
Example 2: To specify multiple dimensions
The following put-metric-data example illustrates how to specify multiple dimensions. Each dimension is specified as a Name=Value pair. Multiple dimensions are separated by a comma.

```
aws cloudwatch put-metric-data \
    --metric-name {{Buffers}} \
    --namespace {{MyNameSpace}} \
    --unit {{Bytes}} \
    --value {{231434333}} \
    --dimensions {{InstanceID=1-23456789,InstanceType=m1.small}}
```
This command produces no output.
For more information, see [Metrics concepts](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch_concepts.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [PutMetricData](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudwatch/put-metric-data.html) in *AWS CLI Command Reference*.
