---
title: "CloudWatch examples using AWS CLI: disable-alarm-actions"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudwatch_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudWatch examples using AWS CLI: disable-alarm-actions."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudwatch-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudwatch-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudwatch-code-examples-7.md
---

# CloudWatch examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudwatch_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudWatch examples using AWS CLI: disable-alarm-actions.

## disable-alarm-actions

<a name="cloudwatch_DisableAlarmActions_cli_topic"></a>

The following code example shows how to use disable-alarm-actions.

AWS CLI
To disable actions for an alarm
The following disable-alarm-actions example disables all actions for the alarm named myalarm.

```
aws cloudwatch disable-alarm-actions \
    --alarm-names {{myalarm}}
```
This command produces no output.
This command returns to the prompt if successful.
For more information, see [Alarm actions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/alarm-actions.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [DisableAlarmActions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudwatch/disable-alarm-actions.html) in *AWS CLI Command Reference*.

## disable-insight-rules

<a name="cloudwatch_DisableInsightRules_cli_topic"></a>

The following code example shows how to use disable-insight-rules.

AWS CLI
To disable specified contributor insight rules
The following disable-insight-rules example disables two contributor insights rules named Rule-A and Rule-B in the specified account.

```
aws cloudwatch disable-insight-rules \
    --rule-names {{Rule-A}} {{Rule-B}}
```
Output:

```
{
    "Failures": []
}
```
For more information, see [Use Contributor Insights to analyze high-cardinality data](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/ContributorInsights.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [DisableInsightRules](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudwatch/disable-insight-rules.html) in *AWS CLI Command Reference*.

## enable-alarm-actions

<a name="cloudwatch_EnableAlarmActions_cli_topic"></a>

The following code example shows how to use enable-alarm-actions.

AWS CLI
To enable all actions for an alarm
The following enable-alarm-actions example enables all actions for the alarm named myalarm.

```
aws cloudwatch enable-alarm-actions \
    --alarm-names {{myalarm}}
```
This command produces no output.
This command returns to the prompt if successful.
For more information, see [Alarm actions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/alarm-actions.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [EnableAlarmActions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudwatch/enable-alarm-actions.html) in *AWS CLI Command Reference*.

## enable-insight-rules

<a name="cloudwatch_EnableInsightRules_cli_topic"></a>

The following code example shows how to use enable-insight-rules.

AWS CLI
To enable specified contributor insight rules
The following enable-insight-rules example enables two contributor insights rules named Rule-A and Rule-B in the specified account.

```
aws cloudwatch enable-insight-rules \
    --rule-names {{Rule-A}} {{Rule-B}}
```
Output:

```
{
    "Failures": []
}
```
For more information, see [Use Contributor Insights to analyze high-cardinality data](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/ContributorInsights.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [EnableInsightRules](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudwatch/enable-insight-rules.html) in *AWS CLI Command Reference*.
