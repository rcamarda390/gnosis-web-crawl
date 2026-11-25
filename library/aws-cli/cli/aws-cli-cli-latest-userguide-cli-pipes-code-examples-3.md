---
title: "EventBridge Pipes examples using AWS CLI: start-pipe"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_pipes_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use EventBridge Pipes examples using AWS CLI: start-pipe."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pipes-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pipes-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pipes-code-examples-4.md
---

# EventBridge Pipes examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_pipes_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use EventBridge Pipes examples using AWS CLI: start-pipe.

## start-pipe

<a name="pipes_StartPipe_cli_topic"></a>

The following code example shows how to use start-pipe.

AWS CLI
To start an existing pipe
The following start-pipe example starts a Pipe named Demo_Pipe in the specified account.

```
aws pipes start-pipe \
    --name {{Demo_Pipe}}
```
Output:

```
{
    "Arn": "arn:aws:pipes:us-west-2:123456789012:pipe/Demo_Pipe",
    "Name": "Demo_Pipe",
    "DesiredState": "RUNNING",
    "CurrentState": "STARTING",
    "CreationTime": "2024-10-08T09:29:10-05:00",
    "LastModifiedTime": "2024-10-08T10:17:24-05:00"
}
```
For more information, see [Starting or stopping an Amazon EventBridge pipe](https://docs.aws.amazon.com/eventbridge/latest/userguide/pipes-start-stop.html) in the *Amazon EventBridge User Guide*.
+  For API details, see [StartPipe](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pipes/start-pipe.html) in *AWS CLI Command Reference*.

## stop-pipe

<a name="pipes_StopPipe_cli_topic"></a>

The following code example shows how to use stop-pipe.

AWS CLI
To stop an existing pipe
The following stop-pipe example stops a Pipe named Demo_Pipe in the specified account.

```
aws pipes stop-pipe \
    --name {{Demo_Pipe}}
```
Output:

```
{
    "Arn": "arn:aws:pipes:us-west-2:123456789012:pipe/Demo_Pipe",
    "Name": "Demo_Pipe",
    "DesiredState": "STOPPED",
    "CurrentState": "STOPPING",
    "CreationTime": "2024-10-08T09:29:10-05:00",
    "LastModifiedTime": "2024-10-08T09:29:49-05:00"
}
```
For more information, see [Starting or stopping an Amazon EventBridge pipe](https://docs.aws.amazon.com/eventbridge/latest/userguide/pipes-start-stop.html) in the *Amazon EventBridge User Guide*.
+  For API details, see [StopPipe](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pipes/stop-pipe.html) in *AWS CLI Command Reference*.

## tag-resource

<a name="pipes_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To Tag an existing pipe
The following tag-resource example tags a Pipe named Demo_Pipe.

```
aws pipes tag-resource \
    --resource-arn {{arn:aws:pipes:us-west-2:123456789012:pipe/Demo_Pipe}} \
    --tags {{stack=Production}}
```
This command produces no output.
For more information, see [Amazon EventBridge Pipes concepts](https://docs.aws.amazon.com/eventbridge/latest/userguide/pipes-concepts.html) in the *Amazon EventBridge User Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pipes/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="pipes_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove a Tag from an existing pipe
The following untag-resource example removes a tag with the key stack from the Pipe named Demo_Pipe.

```
aws pipes untag-resource \
    --resource-arn {{arn:aws:pipes:us-west-2:123456789012:pipe/Demo_Pipe}} \
    --tag-keys {{stack}}
```
This command produces no output.
For more information, see [Amazon EventBridge Pipes concepts](https://docs.aws.amazon.com/eventbridge/latest/userguide/pipes-concepts.html) in the *Amazon EventBridge User Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pipes/untag-resource.html) in *AWS CLI Command Reference*.
