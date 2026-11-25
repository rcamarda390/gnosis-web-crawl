---
title: "Amazon IVS Chat examples using AWS CLI: create-room"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ivschat_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon IVS Chat examples using AWS CLI: create-room."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivschat-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivschat-code-examples-3.md
---

# Amazon IVS Chat examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ivschat_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon IVS Chat examples using AWS CLI: create-room.

## create-room

<a name="ivschat_CreateRoom_cli_topic"></a>

The following code example shows how to use create-room.

AWS CLI
To create a room
The following create-room example creates a new room.

```
aws ivschat create-room \
    --name {{"test-room-1"}} \
    --logging-configuration-identifiers {{"arn:aws:ivschat:us-west-2:123456789012:logging-configuration/ABcdef34ghIJ"}} \
    --maximum-message-length {{256}} \
    --maximum-message-rate-per-second {{5}}
```
Output:

```
{
    "arn": "arn:aws:ivschat:us-west-2:12345689012:room/g1H2I3j4k5L6",
    "id": "g1H2I3j4k5L6",
    "createTime": "2022-03-16T04:44:09+00:00",
    "loggingConfigurationIdentifiers": ["arn:aws:ivschat:us-west-2:123456789012:logging-configuration/ABcdef34ghIJ"],
    "maximumMessageLength": 256,
    "maximumMessageRatePerSecond": 5,
    "name": "test-room-1",
    "tags": {},
    "updateTime": "2022-03-16T07:22:09+00:00"
}
```
For more information, see [Step 2: Create a Chat Room](https://docs.aws.amazon.com/ivs/latest/userguide/getting-started-chat.html) in the *Amazon Interactive Video Service User Guide*.
+  For API details, see [CreateRoom](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivschat/create-room.html) in *AWS CLI Command Reference*.

## delete-logging-configuration

<a name="ivschat_DeleteLoggingConfiguration_cli_topic"></a>

The following code example shows how to use delete-logging-configuration.

AWS CLI
To delete a chat LoggingConfiguration resource
The following delete-logging-configuration example deletes the LoggingConfiguration resource for the specified ARN.

```
aws ivschat delete-logging-configuration \
    --identifier {{"arn:aws:ivschat:us-west-2:123456789012:logging-configuration/ABcdef34ghIJ"}}
```
This command produces no output.
For more information, see [Getting Started with Amazon IVS Chat](https://docs.aws.amazon.com/ivs/latest/userguide/getting-started-chat.html) in the *Amazon Interactive Video Service User Guide*.
+  For API details, see [DeleteLoggingConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivschat/delete-logging-configuration.html) in *AWS CLI Command Reference*.

## delete-message

<a name="ivschat_DeleteMessage_cli_topic"></a>

The following code example shows how to use delete-message.

AWS CLI
To delete messages from a specified room
The following delete-message example sends an even to the specified room, which directs clients to delete the specified message: that is, unrender it from view and delete it from the client's chat history.

```
aws ivschat delete-message \
    --room-identifier {{"arn:aws:ivschat:us-west-2:12345689012:room/g1H2I3j4k5L6"}} \
    --id {{"ABC123def456"}} \
    --reason {{"Message contains profanity"}}
```
Output:

```
{
    "id": "12345689012"
}
```
For more information, see [Getting Started with Amazon IVS Chat](https://docs.aws.amazon.com/ivs/latest/userguide/getting-started-chat.html) in the *Amazon Interactive Video Service User Guide*.
+  For API details, see [DeleteMessage](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivschat/delete-message.html) in *AWS CLI Command Reference*.

## delete-room

<a name="ivschat_DeleteRoom_cli_topic"></a>

The following code example shows how to use delete-room.

AWS CLI
To delete a room
The following delete-room example deletes the specified room. Connected clients are disconnected. On success it returns HTTP 204 with an empty response body.

```
aws ivschat delete-room \
    --identifier {{"arn:aws:ivschat:us-west-2:12345689012:room/g1H2I3j4k5L6"}}
```
This command produces no output.
For more information, see [Getting Started with Amazon IVS Chat](https://docs.aws.amazon.com/ivs/latest/userguide/getting-started-chat.html) in the *Amazon Interactive Video Service User Guide*.
+  For API details, see [DeleteRoom](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivschat/delete-room.html) in *AWS CLI Command Reference*.
