---
title: "CloudWatch Logs examples using AWS CLI: delete-retention-policy"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudwatch-logs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudWatch Logs examples using AWS CLI: delete-retention-policy."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudwatch-logs-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudwatch-logs-code-examples-3.md
---

# CloudWatch Logs examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudwatch-logs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudWatch Logs examples using AWS CLI: delete-retention-policy.

## delete-retention-policy

<a name="cloudwatch-logs_DeleteRetentionPolicy_cli_topic"></a>

The following code example shows how to use delete-retention-policy.

AWS CLI
To delete the retention policy of a log group
The following delete-retention-policy example removes the retention policy that has previously been applied to a log group named my-logs.

```
aws logs delete-retention-policy \
    --log-group-name {{my-logs}}
```
This command produces no output.
For more information, see [Working with log groups and log streams](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/Working-with-log-groups-and-streams.html) in the *Amazon CloudWatch Logs User Guide*.
+  For API details, see [DeleteRetentionPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/logs/delete-retention-policy.html) in *AWS CLI Command Reference*.

## describe-log-groups

<a name="cloudwatch-logs_DescribeLogGroups_cli_topic"></a>

The following code example shows how to use describe-log-groups.

AWS CLI
To describe a log group
The following describe-log-groups example describes a log group named my-logs.

```
aws logs describe-log-groups \
    --log-group-name-prefix {{my-logs}}
```
Output:

```
{
    "logGroups": [
        {
            "storedBytes": 0,
            "metricFilterCount": 0,
            "creationTime": 1433189500783,
            "logGroupName": "my-logs",
            "retentionInDays": 5,
            "arn": "arn:aws:logs:us-west-2:0123456789012:log-group:my-logs:*"
        }
    ]
}
```
For more information, see [Working with log groups and log streams](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/Working-with-log-groups-and-streams.html) in the *Amazon CloudWatch Logs User Guide*.
+  For API details, see [DescribeLogGroups](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/logs/describe-log-groups.html) in *AWS CLI Command Reference*.

## describe-log-streams

<a name="cloudwatch-logs_DescribeLogStreams_cli_topic"></a>

The following code example shows how to use describe-log-streams.

AWS CLI
To describe the log streams in a log group
The following describe-log-streams example shows all log streams starting with the prefix 2015 in the log group my-logs.

```
aws logs describe-log-streams \
    --log-group-name {{my-logs}} \
    --log-stream-name-prefix {{2015}}
```
Output:

```
{
    "logStreams": [
        {
            "creationTime": 1433189871774,
            "arn": "arn:aws:logs:us-west-2:0123456789012:log-group:my-logs:log-stream:20150531",
            "logStreamName": "20150531",
            "storedBytes": 0
        },
        {
            "creationTime": 1433189873898,
            "arn": "arn:aws:logs:us-west-2:0123456789012:log-group:my-logs:log-stream:20150601",
            "logStreamName": "20150601",
            "storedBytes": 0
        }
    ]
}
```
For more information, see [Working with log groups and log streams](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/Working-with-log-groups-and-streams.html) in the *Amazon CloudWatch Logs User Guide*.
+  For API details, see [DescribeLogStreams](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/logs/describe-log-streams.html) in *AWS CLI Command Reference*.
