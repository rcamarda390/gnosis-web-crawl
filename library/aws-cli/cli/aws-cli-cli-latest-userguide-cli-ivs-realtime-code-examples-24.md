---
title: "Amazon IVS Real-Time Streaming examples using AWS CLI: stop-participant-replication"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ivs-realtime_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon IVS Real-Time Streaming examples using AWS CLI: stop-participant-replication."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivs-realtime-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivs-realtime-code-examples-23.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivs-realtime-code-examples-25.md
---

# Amazon IVS Real-Time Streaming examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ivs-realtime_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon IVS Real-Time Streaming examples using AWS CLI: stop-participant-replication.

## stop-participant-replication

<a name="ivs-realtime_StopParticipantReplication_cli_topic"></a>

The following code example shows how to use stop-participant-replication.

AWS CLI
To stop replicating a participant from one stage to another stage
The following stop-participant-replication example stops replicating a participant from a source stage to a destination stage, with each stage specified by its ARN (Amazon Resource Name).

```
aws ivs-realtime stop-participant-replication \
    --source-stage-arn {{arn:aws:ivs:us-west-2:123456789012:stage/abcdABCDefgh}} \
    --destination-stage-arn {{arn:aws:ivs:us-west-2:123456789111:stage/bcdABCDefghi}} \
    --participant-id {{abCDEf12GHIj}}
```
Output:

```
{
    "accessControlAllowOrigin": "*",
    "accessControlExposeHeaders": "Access-Control-Allow-Origin,Access-Control-Expose-Headers,Cache-Control,Content-Length,Content-Security-Policy,Content-Type,date,Strict-Transport-Security,x-amz-apigw-id,x-amzn-errormessage,x-amzn-errortype,x-amzn-requestid,x-amzn-trace-id,X-Content-Type-Options,X-Frame-Options",
    "cacheControl": "no-store, no-cache",
    "contentSecurityPolicy": "default-src 'self'; upgrade-insecure-requests;",
    "strictTransportSecurity": "max-age:47304000; includeSubDomains",
    "xContentTypeOptions": "nosniff",
    "xFrameOptions": "DENY"
}
```
For more information, see [IVS Participant Replication](https://docs.aws.amazon.com/ivs/latest/RealTimeUserGuide/rt-participant-replication.html) in the *Amazon IVS Real-Time Streaming User Guide*.
+  For API details, see [StopParticipantReplication](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivs-realtime/stop-participant-replication.html) in *AWS CLI Command Reference*.

## update-ingest-configuration

<a name="ivs-realtime_UpdateIngestConfiguration_cli_topic"></a>

The following code example shows how to use update-ingest-configuration.

AWS CLI
To update an ingest configuration
The following update-ingest-configuration example updates an ingest configuration to attach it to a stage.

```
aws ivs-realtime update-ingest-configuration \
    --arn {{arn:aws:ivs:us-west-2:123456789012:ingest-configuration/AbCdEfGh1234}} \
    --stage-arn {{arn:aws:ivs:us-west-2:123456789012:stage/abcdABCDefgh}}
```
Output:

```
{
    "ingestConfiguration": {
        "name": "ingest1",
        "arn": "arn:aws:ivs:us-west-2:123456789012:ingest-configuration/AbCdEfGh1234",
        "ingestProtocol": "RTMPS",
        "streamKey": "rt_123456789012_us-west-2_AbCdEfGh1234_abcd1234efgh5678ijkl9012MNOP34",
        "stageArn": "arn:aws:ivs:us-west-2:123456789012:stage/abcdABCDefgh",
        "participantId": "xyZ654abC321",
        "state": "INACTIVE",
        "userId": "",
        "tags": {}
    }
}
```
For more information, see [IVS Stream Ingest \| Real-Time Streaming](https://docs.aws.amazon.com/ivs/latest/RealTimeUserGuide/rt-stream-ingest.html) in the *Amazon Interactive Video Service User Guide*.
+  For API details, see [UpdateIngestConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivs-realtime/update-ingest-configuration.html) in *AWS CLI Command Reference*.

## update-stage

<a name="ivs-realtime_UpdateStage_cli_topic"></a>

The following code example shows how to use update-stage.

AWS CLI
Example 1: To update a stage's configuration
The following update-stage example updates a stage for a specified stage ARN to update the stage name and configure individual participant recording with thumbnail recording enabled.

```
aws ivs-realtime update-stage \
    --arn {{arn:aws:ivs:us-west-2:123456789012:stage/abcdABCDefgh}} \
    --auto-participant-recording-configuration '{{{"mediaTypes": ["AUDIO_VIDEO"],"storageConfigurationArn": "arn:aws:ivs:us-west-2:123456789012:storage-configuration/abcdABCDefgh", "recordingReconnectWindowSeconds": 100,
        "thumbnailConfiguration": {"recordingMode": "INTERVAL","storage": ["SEQUENTIAL"],"targetIntervalSeconds": 60},
        "hlsConfiguration": {"targetSegmentDurationSeconds": 5}}}}' \
    --name {{stage1a}}
```
Output:
