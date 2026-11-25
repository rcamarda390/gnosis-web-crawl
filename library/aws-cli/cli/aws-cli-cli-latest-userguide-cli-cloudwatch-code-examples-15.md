---
title: "CloudWatch examples using AWS CLI: put-metric-stream"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudwatch_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudWatch examples using AWS CLI: put-metric-stream."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudwatch-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudwatch-code-examples-14.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudwatch-code-examples-16.md
---

# CloudWatch examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudwatch_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudWatch examples using AWS CLI: put-metric-stream.

## put-metric-stream

<a name="cloudwatch_PutMetricStream_cli_topic"></a>

The following code example shows how to use put-metric-stream.

AWS CLI
To create a metric stream
The following put-metric-stream example creates a metric stream named QuickFull-GuaFb in the specified account.

```
aws cloudwatch put-metric-stream \
    --name {{QuickFull-GuaFbs}} \
    --firehose-arn {{arn:aws:firehose:us-west-2:123456789012:deliverystream/MetricStreams-QuickFull-GuaFbs-WnySbECG}} \
    --role-arn {{arn:aws:iam::123456789012:role/service-role/MetricStreams-FirehosePutRecords-JN10W9B3}} \
    --output-format {{json}} \
    --no-include-linked-accounts-metrics
```
Output:

```
{
    "Arn": "arn:aws:cloudwatch:us-west-2:123456789012:metric-stream/QuickFull-GuaFbs"
}
```
For more information, see [Set up a metric stream](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-metric-streams-setup.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [PutMetricStream](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudwatch/put-metric-stream.html) in *AWS CLI Command Reference*.

## set-alarm-state

<a name="cloudwatch_SetAlarmState_cli_topic"></a>

The following code example shows how to use set-alarm-state.

AWS CLI
To temporarily change the state of an alarm
The following set-alarm-state example temporarily changes the state of an Amazon CloudWatch alarm named "myalarm" and sets it to the ALARM state for testing purposes.

```
aws cloudwatch set-alarm-state \
    --alarm-name {{"myalarm"}} \
    --state-value {{ALARM}} \
    --state-reason {{"testing purposes"}}
```
This command produces no output.
This command returns to the prompt if successful.
For more information, see [Using Amazon CloudWatch alarms](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Alarms.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [SetAlarmState](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudwatch/set-alarm-state.html) in *AWS CLI Command Reference*.

## start-metric-streams

<a name="cloudwatch_StartMetricStreams_cli_topic"></a>

The following code example shows how to use start-metric-streams.

AWS CLI
To start a specified metric stream
The following start-metric-streams example starts the metric stream named QuickFull-GuaFbs in the specified account.

```
aws cloudwatch start-metric-streams \
    --names {{QuickFull-GuaFbs}}
```
This command produces no output.
For more information, see [Use metric streams](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Metric-Streams.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [StartMetricStreams](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudwatch/start-metric-streams.html) in *AWS CLI Command Reference*.

## stop-metric-streams

<a name="cloudwatch_StopMetricStreams_cli_topic"></a>

The following code example shows how to use stop-metric-streams.

AWS CLI
To stop a specified metric stream
The following stop-metric-streams example stops the metric stream named QuickFull-GuaFbs in the specified account.

```
aws cloudwatch stop-metric-streams \
    --names {{QuickFull-GuaFbs}}
```
This command produces no output.
For more information, see [Use metric streams](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Metric-Streams.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [StopMetricStreams](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudwatch/stop-metric-streams.html) in *AWS CLI Command Reference*.
