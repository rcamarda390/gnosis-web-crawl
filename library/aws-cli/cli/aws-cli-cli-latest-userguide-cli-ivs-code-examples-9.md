---
title: "Amazon IVS examples using AWS CLI: get-recording-configuration"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ivs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon IVS examples using AWS CLI: get-recording-configuration."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivs-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivs-code-examples-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivs-code-examples-10.md
---

# Amazon IVS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ivs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon IVS examples using AWS CLI: get-recording-configuration.

## get-recording-configuration

<a name="ivs_GetRecordingConfiguration_cli_topic"></a>

The following code example shows how to use get-recording-configuration.

AWS CLI
To get information about a RecordingConfiguration resource
The following get-recording-configuration example gets information about the RecordingConfiguration resource for the specified ARN.

```
aws ivs get-recording-configuration \
    --arn {{"arn:aws:ivs:us-west-2:123456789012:recording-configuration/ABcdef34ghIJ"}}
```
Output:

```
{
    "recordingConfiguration": {
        "arn": "arn:aws:ivs:us-west-2:123456789012:recording-configuration/ABcdef34ghIJ",
        "destinationConfiguration": {
            "s3": {
                "bucketName": "demo-recording-bucket"
            }
        },
        "name": "test-recording-config",
        "recordingReconnectWindowSeconds": 60,
        "state": "ACTIVE",
        "tags": {
            "key1" : "value1",
            "key2" : "value2"
        },
        "thumbnailConfiguration": {
            "recordingMode": "INTERVAL",
            "targetIntervalSeconds": 1,
            "resolution": "LOWEST_RESOLUTION",
            "storage": [
                "LATEST"
            ]
        },
        "renditionConfiguration": {
            "renditionSelection": "CUSTOM",
            "renditions": [
                "HD"
            ]
        }
    }
}
```
For more information, see [Record to Amazon S3](https://docs.aws.amazon.com/ivs/latest/userguide/record-to-s3.html) in the *Amazon Interactive Video Service User Guide*.
+  For API details, see [GetRecordingConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivs/get-recording-configuration.html) in *AWS CLI Command Reference*.

## get-stream-key

<a name="ivs_GetStreamKey_cli_topic"></a>

The following code example shows how to use get-stream-key.

AWS CLI
To get information about a stream
The following get-stream-key example gets information about the specified stream key.

```
aws ivs get-stream-key \
    --arn {{arn:aws:ivs:us-west-2:123456789012:stream-key/skSKABCDefgh}}
```
Output:

```
{
    "streamKey": {
        "arn": "arn:aws:ivs:us-west-2:123456789012:stream-key/skSKABCDefgh",
        "value": "sk_us-west-2_abcdABCDefgh_567890abcdef",
        "channelArn": "arn:aws:ivs:us-west-2:123456789012:channel/abcdABCDefgh",
        "tags": {}
    }
}
```
For more information, see [Create a Channel](https://docs.aws.amazon.com/ivs/latest/LowLatencyUserGuide/getting-started-create-channel.html) in the *IVS Low-Latency User Guide*.
+  For API details, see [GetStreamKey](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivs/get-stream-key.html) in *AWS CLI Command Reference*.

## get-stream-session

<a name="ivs_GetStreamSession_cli_topic"></a>

The following code example shows how to use get-stream-session.

AWS CLI
To get metadata for a specified stream
The following get-stream-session example gets the metadata configuration for the specified channel ARN (Amazon Resource Name) and the specified stream; if streamId is not provided, the most recent stream for the channel is selected.

```
aws ivs get-stream-session \
    --channel-arn '{{arn:aws:ivs:us-west-2:123456789012:channel/abcdABCDefgh}}' \
    --stream-id '{{st-1A2b3C4d5E6f7G8h9I0j1K2l}}'
```
Output:
