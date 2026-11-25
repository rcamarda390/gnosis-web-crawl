---
title: "CloudWatch examples using AWS CLI: put-anomaly-detector"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudwatch_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudWatch examples using AWS CLI: put-anomaly-detector."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudwatch-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudwatch-code-examples-12.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudwatch-code-examples-14.md
---

# CloudWatch examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudwatch_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudWatch examples using AWS CLI: put-anomaly-detector.

## put-anomaly-detector

<a name="cloudwatch_PutAnomalyDetector_cli_topic"></a>

The following code example shows how to use put-anomaly-detector.

AWS CLI
To create an anomaly detection model
The following put-anomaly-detector example creates an anomaly detection model for a CloudWatch metric.

```
aws cloudwatch put-anomaly-detector \
    --namespace {{AWS/Logs}} \
    --metric-name {{IncomingBytes}} \
    --stat {{SampleCount}}
```
This command produces no output.
For more information, see [Using CloudWatch anomaly detection](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Anomaly_Detection.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [PutAnomalyDetector](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudwatch/put-anomaly-detector.html) in *AWS CLI Command Reference*.

## put-composite-alarm

<a name="cloudwatch_PutCompositeAlarm_cli_topic"></a>

The following code example shows how to use put-composite-alarm.

AWS CLI
To create a composite cloudwatch alarm
The following put-composite-alarm example creates a composite alarm named ProdAlarm in the specified account.

```
aws cloudwatch put-composite-alarm \
    --alarm-name {{ProdAlarm}} \
    --alarm-rule {{"ALARM(CPUUtilizationTooHigh) AND ALARM(MemUsageTooHigh)"}} \
    --alarm-actions {{arn:aws:sns:us-west-2:123456789012:demo}} \
    --actions-enabled
```
This command produces no output.
For more information, see [Create a composite alarm](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Create_Composite_Alarm_How_To.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [PutCompositeAlarm](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudwatch/put-composite-alarm.html) in *AWS CLI Command Reference*.

## put-dashboard

<a name="cloudwatch_PutDashboard_cli_topic"></a>

The following code example shows how to use put-dashboard.

AWS CLI
To create a dashboard
The following put-dashboard example creates a dashboard named Dashboard-A in the specified account.

```
aws cloudwatch put-dashboard \
    --dashboard-name {{Dashboard-A}} \
    --dashboard-body '{{{"widgets":[{"height":6,"width":6,"y":0,"x":0,"type":"metric","properties":{"view":"timeSeries","stacked":false,"metrics":[["Namespace","CPUUtilization","Environment","Prod","Type","App"]],"region":"us-west-2"}}]}}}'
```
Output:

```
{
    "DashboardValidationMessages": []
}
```
For more information, see [Creating a CloudWatch dashboard](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/create_dashboard.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [PutDashboard](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudwatch/put-dashboard.html) in *AWS CLI Command Reference*.

## put-insight-rule

<a name="cloudwatch_PutInsightRule_cli_topic"></a>

The following code example shows how to use put-insight-rule.

AWS CLI
To create a contributor insights rule
The following put-insight-rule example creates a Contributor Insights rule named VPCFlowLogsContributorInsights in the specified account.

```
aws cloudwatch put-insight-rule \
    --rule-name {{VPCFlowLogsContributorInsights}} \
    --rule-definition {{file://insight-rule.json}} \
    --rule-state {{ENABLED}}
```
Contents of insight-rule.json:

```
{
    "Schema": {
        "Name": "CloudWatchLogRule",
        "Version": 1
    },
    "AggregateOn": "Count",
    "Contribution": {
        "Filters": [],
        "Keys": [
            "tcp-flag"
        ]
    },
    "LogFormat": "CLF",
    "LogGroupNames": [
        "/vpc/flowlogs/*"
    ],
    "Fields": {
        "23": "tcp-flag"
    }
}
```
This command produces no output.
For more information, see [Create a Contributor Insights rule in CloudWatch](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/ContributorInsights-CreateRule.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [PutInsightRule](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudwatch/put-insight-rule.html) in *AWS CLI Command Reference*.
