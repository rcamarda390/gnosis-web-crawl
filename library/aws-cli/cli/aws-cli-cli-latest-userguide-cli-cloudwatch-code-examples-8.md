---
title: "CloudWatch examples using AWS CLI: get-metric-data"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudwatch_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudWatch examples using AWS CLI: get-metric-data."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudwatch-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudwatch-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudwatch-code-examples-9.md
---

# CloudWatch examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudwatch_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudWatch examples using AWS CLI: get-metric-data.

## get-metric-data

<a name="cloudwatch_GetMetricData_cli_topic"></a>

The following code example shows how to use get-metric-data.

AWS CLI
Example 1: To get the Average Total IOPS for the specified EC2 using math expression
The following get-metric-data example retrieves CloudWatch metric values for the EC2 instance with InstanceID i-abcdef using metric math exprssion that combines EBSReadOps and EBSWriteOps metrics.

```
aws cloudwatch get-metric-data \
    --metric-data-queries {{file://file.json}} \
    --start-time {{2024-09-29T22:10:00Z}} \
    --end-time {{2024-09-29T22:15:00Z}}
```
Contents of file.json:

```
[
    {
        "Id": "m3",
        "Expression": "(m1+m2)/300",
        "Label": "Avg Total IOPS"
    },
    {
        "Id": "m1",
        "MetricStat": {
            "Metric": {
                "Namespace": "AWS/EC2",
                "MetricName": "EBSReadOps",
                "Dimensions": [
                    {
                        "Name": "InstanceId",
                        "Value": "i-abcdef"
                    }
                ]
            },
            "Period": 300,
            "Stat": "Sum",
            "Unit": "Count"
        },
        "ReturnData": false
    },
    {
        "Id": "m2",
        "MetricStat": {
            "Metric": {
                "Namespace": "AWS/EC2",
                "MetricName": "EBSWriteOps",
                "Dimensions": [
                    {
                        "Name": "InstanceId",
                        "Value": "i-abcdef"
                    }
                ]
            },
            "Period": 300,
            "Stat": "Sum",
            "Unit": "Count"
        },
        "ReturnData": false
    }
]
```
Output:

## get-metric-data (cont. 1)

```
{
    "MetricDataResults": [
        {
            "Id": "m3",
            "Label": "Avg Total IOPS",
            "Timestamps": [
                "2024-09-29T22:10:00+00:00"
            ],
            "Values": [
                96.85
            ],
            "StatusCode": "Complete"
        }
    ],
    "Messages": []
}
```
Example 2: To monitor the estimated AWS charges using CloudWatch billing metrics
The following get-metric-data example retrieves EstimatedCharges CloudWatch metric from AWS/Billing namespace.

```
aws cloudwatch get-metric-data \
    --metric-data-queries '{{[{"Id":"m1","MetricStat":{"Metric":{"Namespace":"AWS/Billing","MetricName":"EstimatedCharges","Dimensions":[{"Name":"Currency","Value":"USD"}]},"Period":21600,"Stat":"Maximum"}}]}}' \
    --start-time {{2024-09-26T12:00:00Z}} \
    --end-time {{2024-09-26T18:00:00Z}} \
    --region {{us-east-1}}
```
Output:

```
{
    "MetricDataResults": [
        {
            "Id": "m1",
            "Label": "EstimatedCharges",
            "Timestamps": [
                "2024-09-26T12:00:00+00:00"
            ],
            "Values": [
                542.38
            ],
            "StatusCode": "Complete"
        }
    ],
    "Messages": []
}
```
For more information, see [Using math expressions with CloudWatch metrics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/using-metric-math.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [GetMetricData](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudwatch/get-metric-data.html) in *AWS CLI Command Reference*.

## get-metric-statistics

<a name="cloudwatch_GetMetricStatistics_cli_topic"></a>

The following code example shows how to use get-metric-statistics.

AWS CLI
Example 1: To get the CPU utilization per EC2 instance
The following get-metric-statistics example gets the CPU utilization for an EC2 instance with the ID i-abcdef.

```
aws cloudwatch get-metric-statistics \
    --metric-name {{CPUUtilization}} \
    --start-time {{2014-04-08T23:18:00Z}} \
    --end-time {{2014-04-09T23:18:00Z}} \
    --period {{3600}} \
    --namespace {{AWS/EC2}} \
    --statistics {{Maximum}} \
    --dimensions {{Name=InstanceId,Value=i-abcdef}}
```
Output:
