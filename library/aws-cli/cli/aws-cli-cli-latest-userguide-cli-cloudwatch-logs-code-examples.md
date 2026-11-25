---
title: "CloudWatch Logs examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudwatch-logs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudWatch Logs examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudwatch-logs-code-examples-2.md
---

# CloudWatch Logs examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudwatch-logs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudWatch Logs examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with CloudWatch Logs.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## create-log-group

<a name="cloudwatch-logs_CreateLogGroup_cli_topic"></a>

The following code example shows how to use create-log-group.

AWS CLI
To create a log group
The following create-log-group example creates a log group named my-logs.

```
aws logs create-log-group \
    --log-group-name {{my-logs}}
```
This command produces no output.
For more information, see [Working with log groups and log streams](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/Working-with-log-groups-and-streams.html) in the *Amazon CloudWatch Logs User Guide*.
+  For API details, see [CreateLogGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/logs/create-log-group.html) in *AWS CLI Command Reference*.

## create-log-stream

<a name="cloudwatch-logs_CreateLogStream_cli_topic"></a>

The following code example shows how to use create-log-stream.

AWS CLI
To create a log stream
The following create-log-stream example creates a log stream named 20150601 in the log group my-logs.

```
aws logs create-log-stream \
    --log-group-name {{my-logs}} \
    --log-stream-name {{20150601}}
```
This command produces no output.
For more information, see [Working with log groups and log streams](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/Working-with-log-groups-and-streams.html) in the *Amazon CloudWatch Logs User Guide*.
+  For API details, see [CreateLogStream](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/logs/create-log-stream.html) in *AWS CLI Command Reference*.

## delete-log-group

<a name="cloudwatch-logs_DeleteLogGroup_cli_topic"></a>

The following code example shows how to use delete-log-group.

AWS CLI
To delete a log group
The following delete-log-group example deletes a log group named my-logs.

```
aws logs delete-log-group \
    --log-group-name {{my-logs}}
```
This command produces no output.
For more information, see [Working with log groups and log streams](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/Working-with-log-groups-and-streams.html) in the *Amazon CloudWatch Logs User Guide*.
+  For API details, see [DeleteLogGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/logs/delete-log-group.html) in *AWS CLI Command Reference*.

## delete-log-stream

<a name="cloudwatch-logs_DeleteLogStream_cli_topic"></a>

The following code example shows how to use delete-log-stream.

AWS CLI
To delete a log stream
The following delete-log-stream example deletes a log stream named 20150531 from a log group named my-logs.

```
aws logs delete-log-stream \
    --log-group-name {{my-logs}} \
    --log-stream-name {{20150531}}
```
This command produces no output.
For more information, see [Working with log groups and log streams](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/Working-with-log-groups-and-streams.html) in the *Amazon CloudWatch Logs User Guide*.
+  For API details, see [DeleteLogStream](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/logs/delete-log-stream.html) in *AWS CLI Command Reference*.
