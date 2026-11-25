---
title: "Amazon IVS Chat examples using AWS CLI: update-logging-configuration"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ivschat_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon IVS Chat examples using AWS CLI: update-logging-configuration."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivschat-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivschat-code-examples-5.md
---

# Amazon IVS Chat examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ivschat_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon IVS Chat examples using AWS CLI: update-logging-configuration.

## update-logging-configuration

<a name="ivschat_UpdateLoggingConfiguration_cli_topic"></a>

The following code example shows how to use update-logging-configuration.

AWS CLI
To update a room's logging configuration
The following update-logging-configuration example updates a LoggingConfiguration resource with the given data.

```
aws ivschat update-logging-configuration \
    --destination-configuration {{s3={bucketName=demo-logging-bucket}}} \
    --identifier {{"arn:aws:ivschat:us-west-2:123456789012:logging-configuration/ABcdef34ghIJ"}} \
    --name {{"test-logging-config"}}
```
Output:

```
{
    "arn": "arn:aws:ivschat:us-west-2:123456789012:logging-configuration/ABcdef34ghIJ",
    "createTime": "2022-09-14T17:48:00.653000+00:00",
    "destinationConfiguration": {
        "s3": {
            "bucketName": "demo-logging-bucket"
        }
    },
    "id": "ABcdef34ghIJ",
    "name": "test-logging-config",
    "state": "ACTIVE",
    "tags": { "key1" : "value1", "key2" : "value2" },
    "updateTime": "2022-09-14T17:48:01.104000+00:00"
}
```
For more information, see [Getting Started with Amazon IVS Chat](https://docs.aws.amazon.com/ivs/latest/userguide/getting-started-chat.html) in the *Amazon Interactive Video Service User Guide*.
+  For API details, see [UpdateLoggingConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivschat/update-logging-configuration.html) in *AWS CLI Command Reference*.

## update-room

<a name="ivschat_UpdateRoom_cli_topic"></a>

The following code example shows how to use update-room.

AWS CLI
To update a room's configuration
The following update-room example updates the specified room's configuration with the given data.

```
aws ivschat update-room \
    --identifier {{"arn:aws:ivschat:us-west-2:12345689012:room/g1H2I3j4k5L6"}} \
    --logging-configuration-identifiers {{"arn:aws:ivschat:us-west-2:123456789012:logging-configuration/ABcdef34ghIJ"}} \
    --name {{"chat-room-a"}} \
    --maximum-message-length {{256}} \
    --maximum-message-rate-per-second {{5}}
```
Output:

```
{
    "arn": "arn:aws:ivschat:us-west-2:12345689012:room/g1H2I3j4k5L6",
    "createTime": "2022-03-16T04:44:09+00:00",
    "id": "g1H2I3j4k5L6",
    "loggingConfigurationIdentifiers": ["arn:aws:ivschat:us-west-2:123456789012:logging-configuration/ABcdef34ghIJ"],
    "maximumMessageLength": 256,
    "maximumMessageRatePerSecond": 5,
    "name": "chat-room-a",
    "tags": {},
    "updateTime": "2022-03-16T07:22:09+00:00"
}
```
For more information, see [Getting Started with Amazon IVS Chat](https://docs.aws.amazon.com/ivs/latest/userguide/getting-started-chat.html) in the *Amazon Interactive Video Service User Guide*.
+  For API details, see [UpdateRoom](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivschat/update-room.html) in *AWS CLI Command Reference*.
