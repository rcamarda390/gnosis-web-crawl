---
title: "Amazon IVS Chat examples using AWS CLI: disconnect-user"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ivschat_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon IVS Chat examples using AWS CLI: disconnect-user."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivschat-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivschat-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivschat-code-examples-4.md
---

# Amazon IVS Chat examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ivschat_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon IVS Chat examples using AWS CLI: disconnect-user.

## disconnect-user

<a name="ivschat_DisconnectUser_cli_topic"></a>

The following code example shows how to use disconnect-user.

AWS CLI
To disconnect a user from a room
The following disconnect-user example disconnects all connections for the specified user from the specified room. On success it returns HTTP 200 with an empty response body.

```
aws ivschat disconnect-user \
    --room-identifier {{"arn:aws:ivschat:us-west-2:12345689012:room/g1H2I3j4k5L6"}} \
    --user-id {{"ABC123def456"}} \
    --reason {{"Violated terms of service"}}
```
This command produces no output.
For more information, see [Getting Started with Amazon IVS Chat](https://docs.aws.amazon.com/ivs/latest/userguide/getting-started-chat.html) in the *Amazon Interactive Video Service User Guide*.
+  For API details, see [DisconnectUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivschat/disconnect-user.html) in *AWS CLI Command Reference*.

## get-logging-configuration

<a name="ivschat_GetLoggingConfiguration_cli_topic"></a>

The following code example shows how to use get-logging-configuration.

AWS CLI
To get information about a LoggingConfiguration resource
The following get-logging-configuration example gets information about the LoggingConfiguration resource for the specified ARN.

```
aws ivschat get-logging-configuration \
    --identifier {{"arn:aws:ivschat:us-west-2:123456789012:logging-configuration/ABcdef34ghIJ"}}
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
+  For API details, see [GetLoggingConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivschat/get-logging-configuration.html) in *AWS CLI Command Reference*.

## get-room

<a name="ivschat_GetRoom_cli_topic"></a>

The following code example shows how to use get-room.

AWS CLI
To get the specified room
The following get-room example gets information about the specified room.

```
aws ivschat get-room \
    --identifier {{"arn:aws:ivschat:us-west-2:12345689012:room/g1H2I3j4k5L6"}}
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
    "name": "test-room-1",
    "tags": {},
    "updateTime": "2022-03-16T07:22:09+00:00"
}
```
For more information, see [Getting Started with Amazon IVS Chat](https://docs.aws.amazon.com/ivs/latest/userguide/getting-started-chat.html) in the *Amazon Interactive Video Service User Guide*.
+  For API details, see [GetRoom](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivschat/get-room.html) in *AWS CLI Command Reference*.
