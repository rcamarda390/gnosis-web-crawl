---
title: "EventBridge Pipes examples using AWS CLI: describe-pipe"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_pipes_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use EventBridge Pipes examples using AWS CLI: describe-pipe."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pipes-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pipes-code-examples-3.md
---

# EventBridge Pipes examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_pipes_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use EventBridge Pipes examples using AWS CLI: describe-pipe.

## describe-pipe

<a name="pipes_DescribePipe_cli_topic"></a>

The following code example shows how to use describe-pipe.

AWS CLI
To retrieve information about a Pipe
The following describe-pipe example displays information about the Pipe Demo_Pipe in the specified account.

```
aws pipes describe-pipe \
    --name {{Demo_Pipe}}
```
Output:

```
{
    "Arn": "arn:aws:pipes:us-west-2:123456789012:pipe/Demo_Pipe",
    "Name": "Demo_Pipe",
    "DesiredState": "RUNNING",
    "CurrentState": "RUNNING",
    "StateReason": "User initiated",
    "Source": "arn:aws:sqs:us-west-2:123456789012:Demo_Queue",
    "SourceParameters": {
        "SqsQueueParameters": {
            "BatchSize": 1
        }
    },
    "EnrichmentParameters": {},
    "Target": "arn:aws:logs:us-west-2:123456789012:log-group:/aws/pipes/Demo_LogGroup",
    "TargetParameters": {},
    "RoleArn": "arn:aws:iam::123456789012:role/service-role/Amazon_EventBridge_Pipe_Demo_Pipe_28b3aa4f",
    "Tags": {},
    "CreationTime": "2024-10-08T09:29:10-05:00",
    "LastModifiedTime": "2024-10-08T10:23:47-05:00",
    "LogConfiguration": {
        "CloudwatchLogsLogDestination": {
            "LogGroupArn": "arn:aws:logs:us-west-2:123456789012:log-group:/aws/vendedlogs/pipes/Demo_Pipe"
        },
        "Level": "ERROR"
    }
}
```
For more information, see [Amazon EventBridge Pipes concepts](https://docs.aws.amazon.com/eventbridge/latest/userguide/pipes-concepts.html) in the *Amazon EventBridge User Guide*.
+  For API details, see [DescribePipe](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pipes/describe-pipe.html) in *AWS CLI Command Reference*.

## list-pipes

<a name="pipes_ListPipes_cli_topic"></a>

The following code example shows how to use list-pipes.

AWS CLI
To retrieve a list of Pipes
The following list-pipes example shows all the pipes in the specified account.

```
aws pipes list-pipes
```
Output:

```
{
    "Pipes": [
        {
            "Name": "Demo_Pipe",
            "Arn": "arn:aws:pipes:us-west-2:123456789012:pipe/Demo_Pipe",
            "DesiredState": "RUNNING",
            "CurrentState": "RUNNING",
            "StateReason": "User initiated",
            "CreationTime": "2024-10-08T09:29:10-05:00",
            "LastModifiedTime": "2024-10-08T10:23:47-05:00",
            "Source": "arn:aws:sqs:us-west-2:123456789012:Demo_Queue",
            "Target": "arn:aws:logs:us-west-2:123456789012:log-group:/aws/pipes/Demo_LogGroup"
        }
    ]
}
```
For more information, see [Amazon EventBridge Pipes concepts](https://docs.aws.amazon.com/eventbridge/latest/userguide/pipes-concepts.html) in the *Amazon EventBridge User Guide*.
+  For API details, see [ListPipes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pipes/list-pipes.html) in *AWS CLI Command Reference*.

## list-tags-for-resource

<a name="pipes_ListTagsForResource_cli_topic"></a>

The following code example shows how to use list-tags-for-resource.

AWS CLI
To list the tags associated with an existing pipe
The following list-tags-for-resource example lists all the tags associated with a pipe named Demo_Pipe in the specified account.

```
aws pipes list-tags-for-resource \
    --resource-arn {{arn:aws:pipes:us-west-2:123456789012:pipe/Demo_Pipe}}
```
Output:

```
{
    "tags": {
        "stack": "Production",
        "team": "DevOps"
    }
}
```
For more information, see [Amazon EventBridge Pipes concepts](https://docs.aws.amazon.com/eventbridge/latest/userguide/pipes-concepts.html) in the *Amazon EventBridge User Guide*.
+  For API details, see [ListTagsForResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pipes/list-tags-for-resource.html) in *AWS CLI Command Reference*.
