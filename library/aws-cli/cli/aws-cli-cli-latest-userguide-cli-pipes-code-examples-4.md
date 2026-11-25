---
title: "EventBridge Pipes examples using AWS CLI: update-pipe"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_pipes_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use EventBridge Pipes examples using AWS CLI: update-pipe."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pipes-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pipes-code-examples-3.md
---

# EventBridge Pipes examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_pipes_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use EventBridge Pipes examples using AWS CLI: update-pipe.

## update-pipe

<a name="pipes_UpdatePipe_cli_topic"></a>

The following code example shows how to use update-pipe.

AWS CLI
To update an existing pipe
The following update-pipe example updates the Pipe named Demo_Pipe by adding a CloudWatch Log configuration parameter, enure to update the execution role of the pipe so that it has the correct permissions for Log destination.

```
aws pipes update-pipe \
    --name {{Demo_Pipe}} \
    --desired-state {{RUNNING}} \
    --log-configuration {{CloudwatchLogsLogDestination={LogGroupArn=arn:aws:logs:us-west-2:123456789012:log-group:/aws/vendedlogs/pipes/Demo_Pipe},Level=TRACE}} \
    --role-arn {{arn:aws:iam::123456789012:role/service-role/Amazon_EventBridge_Pipe_Demo_Pipe_28b3aa4f}}
```
Output:

```
{
    "Arn": "arn:aws:pipes:us-west-2:123456789012:pipe/Demo_Pipe",
    "Name": "Demo_Pipe",
    "DesiredState": "RUNNING",
    "CurrentState": "UPDATING",
    "CreationTime": "2024-10-08T09:29:10-05:00",
    "LastModifiedTime": "2024-10-08T11:35:48-05:00"
}
```
For more information, see [Amazon EventBridge Pipes concepts](https://docs.aws.amazon.com/eventbridge/latest/userguide/pipes-concepts.html) in the *Amazon EventBridge User Guide*.
+  For API details, see [UpdatePipe](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pipes/update-pipe.html) in *AWS CLI Command Reference*.
