---
title: "Amazon IVS Real-Time Streaming examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ivs-realtime_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon IVS Real-Time Streaming examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivs-realtime-code-examples-2.md
---

# Amazon IVS Real-Time Streaming examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ivs-realtime_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon IVS Real-Time Streaming examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Amazon IVS Real-Time Streaming.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## create-encoder-configuration

<a name="ivs-realtime_CreateEncoderConfiguration_cli_topic"></a>

The following code example shows how to use create-encoder-configuration.

AWS CLI
To create a composition encoder configuration
The following create-encoder-configuration example creates a composition encoder configuration with the specified properties.

```
aws ivs-realtime create-encoder-configuration \
    --name {{test-ec}} \
    --video {{bitrate=3500000,framerate=30.0,height=1080,width=1920}}
```
Output:

```
{
    "encoderConfiguration": {
        "arn": "arn:aws:ivs:us-west-2:123456789012:encoder-configuration/ABabCDcdEFef",
        "name": "test-ec",
        "tags": {},
        "video": {
            "bitrate": 3500000,
            "framerate": 30,
            "height": 1080,
            "width": 1920
        }
    }
}
```
For more information, see [Enabling Multiple Hosts on an Amazon IVS Stream](https://docs.aws.amazon.com/ivs/latest/LowLatencyUserGuide/multiple-hosts.html) in the *Amazon Interactive Video Service User Guide*.
+  For API details, see [CreateEncoderConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivs-realtime/create-encoder-configuration.html) in *AWS CLI Command Reference*.

## create-ingest-configuration

<a name="ivs-realtime_CreateIngestConfiguration_cli_topic"></a>

The following code example shows how to use create-ingest-configuration.

AWS CLI
To create an ingest configuration
The following create-ingest-configuration example creates an ingest configuration using RTMPS protocol.

```
aws ivs-realtime create-ingest-configuration \
    --name {{ingest1}} \
    --ingest-protocol {{rtmps}}
```
Output:

```
{
    "ingestConfiguration": {
        "name": "ingest1",
        "arn": "arn:aws:ivs:us-west-2:123456789012:ingest-configuration/AbCdEfGh1234",
        "ingestProtocol": "RTMPS",
        "streamKey": "rt_123456789012_us-west-2_AbCdEfGh1234_abcd1234efgh5678ijkl9012MNOP34",
        "stageArn": "",
        "participantId": "xyZ654abC321",
        "state": "INACTIVE",
        "userId": "",
        "tags": {}
    }
}
```
For more information, see [IVS Stream Ingest \| Real-Time Streaming](https://docs.aws.amazon.com/ivs/latest/RealTimeUserGuide/rt-stream-ingest.html) in the *Amazon Interactive Video Service User Guide*.
+  For API details, see [CreateIngestConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivs-realtime/create-ingest-configuration.html) in *AWS CLI Command Reference*.

## create-participant-token

<a name="ivs-realtime_CreateParticipantToken_cli_topic"></a>

The following code example shows how to use create-participant-token.

AWS CLI
To create a stage participant token
The following create-participant-token example creates a participant toke for the specified stage.

```
aws ivs-realtime create-participant-token \
    --stage-arn {{arn:aws:ivs:us-west-2:123456789012:stage/abcdABCDefgh}} \
    --user-id {{bob}}
```
Output:

```
{
    "participantToken": {
        "expirationTime": "2023-03-07T09:47:43+00:00",
        "participantId": "ABCDEfghij01234KLMN6789",
        "token": "abcd1234defg5678"
    }
}
```
For more information, see [Enabling Multiple Hosts on an Amazon IVS Stream](https://docs.aws.amazon.com/ivs/latest/userguide/multiple-hosts.html) in the *Amazon Interactive Video Service User Guide*.
+  For API details, see [CreateParticipantToken](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivs-realtime/create-participant-token.html) in *AWS CLI Command Reference*.
