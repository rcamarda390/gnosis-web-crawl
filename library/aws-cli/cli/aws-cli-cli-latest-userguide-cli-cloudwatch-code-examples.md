---
title: "CloudWatch examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudwatch_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudWatch examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudwatch-code-examples-2.md
---

# CloudWatch examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudwatch_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudWatch examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with CloudWatch.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## delete-alarms

<a name="cloudwatch_DeleteAlarms_cli_topic"></a>

The following code example shows how to use delete-alarms.

AWS CLI
To delete an alarm
The following delete-alarms example deletes the Amazon CloudWatch alarm named "myalarm".

```
aws cloudwatch delete-alarms \
    --alarm-names {{myalarm}}
```
This command produces no output.
For more information, see [Edit or delete a CloudWatch alarm](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Edit-CloudWatch-Alarm.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [DeleteAlarms](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudwatch/delete-alarms.html) in *AWS CLI Command Reference*.

## delete-anomaly-detector

<a name="cloudwatch_DeleteAnomalyDetector_cli_topic"></a>

The following code example shows how to use delete-anomaly-detector.

AWS CLI
To delete a specified anomaly detection model
The following delete-anomaly-detector example deletes an anomaly detector model in the specified account.

```
aws cloudwatch delete-anomaly-detector \
    --namespace {{AWS/Logs}} \
    --metric-name {{IncomingBytes}} \
    --stat {{SampleCount}}
```
This command produces no output.
For more information, see [Deleting an anomaly detection model](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Create_Anomaly_Detection_Alarm.html#Delete_Anomaly_Detection_Model) in the *Amazon CloudWatch User Guide*.
+  For API details, see [DeleteAnomalyDetector](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudwatch/delete-anomaly-detector.html) in *AWS CLI Command Reference*.

## delete-dashboards

<a name="cloudwatch_DeleteDashboards_cli_topic"></a>

The following code example shows how to use delete-dashboards.

AWS CLI
To delete specified dashboards
The following delete-dashboards example deletes two dashboards named Dashboard-A and Dashboard-B in the specified account.

```
aws cloudwatch delete-dashboards \
    --dashboard-names {{Dashboard-A}} {{Dashboard-B}}
```
This command produces no output.
For more information, see [Amazon CloudWatch dashboards](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Dashboards.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [DeleteDashboards](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudwatch/delete-dashboards.html) in *AWS CLI Command Reference*.

## delete-insight-rules

<a name="cloudwatch_DeleteInsightRules_cli_topic"></a>

The following code example shows how to use delete-insight-rules.

AWS CLI
To delete specified contributor insights rules
The following delete-insight-rules example deletes two contributor insights rules named Rule-A and Rule-B in the specified account.

```
aws cloudwatch delete-insight-rules \
    --rule-names {{Rule-A}} {{Rule-B}}
```
Output:

```
{
    "Failures": []
}
```
For more information, see [Use Contributor Insights to analyze high-cardinality data](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/ContributorInsights.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [DeleteInsightRules](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudwatch/delete-insight-rules.html) in *AWS CLI Command Reference*.
