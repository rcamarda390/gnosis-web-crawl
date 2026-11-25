---
title: "Amazon IVS Chat examples using AWS CLI: send-event"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ivschat_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon IVS Chat examples using AWS CLI: send-event."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivschat-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivschat-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivschat-code-examples-6.md
---

# Amazon IVS Chat examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ivschat_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon IVS Chat examples using AWS CLI: send-event.

## send-event

<a name="ivschat_SendEvent_cli_topic"></a>

The following code example shows how to use send-event.

AWS CLI
To send an event to a room
The following send-event example sends the given event to the specified room.

```
aws ivschat send-event \
    --room-identifier {{"arn:aws:ivschat:us-west-2:12345689012:room/g1H2I3j4k5L6"}} \
    --event-name {{"SystemMessage"}} \
    --attributes "msgType"="user-notification","msgText"="This chat room will close in 15 minutes."
```
Output:

```
{
    "id": "12345689012"
}
```
For more information, see [Getting Started with Amazon IVS Chat](https://docs.aws.amazon.com/ivs/latest/userguide/getting-started-chat.html) in the *Amazon Interactive Video Service User Guide*.
+  For API details, see [SendEvent](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivschat/send-event.html) in *AWS CLI Command Reference*.

## tag-resource

<a name="ivschat_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To add or update tags for an AWS resource (for example: Room)
The following tag-resource example adds or updates tags for a specified resource ARN (Amazon Resource Name). On success it returns HTTP 200 with an empty response body.

```
aws ivschat tag-resource \
    --resource-arn {{arn:aws:ivschat:us-west-2:12345689012:room/g1H2I3j4k5L6}} \
    --tags {{"tagkey1=tagkeyvalue1, tagkey2=tagkeyvalue2"}}
```
This command produces no output.
For more information, see [Best practices and strategies](https://docs.aws.amazon.com/tag-editor/latest/userguide/best-practices-and-strats.html) in the *Tagging AWS Resources and Tag Editor User Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivschat/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="ivschat_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove tags for an AWS resource (for example: Room)
The following untag-resource example removes the specified tags for a specified resource ARN (Amazon Resource Name). On success it returns HTTP 200 with an empty response body.

```
aws ivschat untag-resource \
    --resource-arn {{arn:aws:ivschat:us-west-2:12345689012:room/g1H2I3j4k5L6}} \
    --tag-keys {{"tagkey1, tagkey2"}}
```
This command produces no output.
For more information, see [Best practices and strategies](https://docs.aws.amazon.com/tag-editor/latest/userguide/best-practices-and-strats.html) in the *Tagging AWS Resources and Tag Editor User Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivschat/untag-resource.html) in *AWS CLI Command Reference*.
