---
title: "Amazon IVS Real-Time Streaming examples using AWS CLI: list-participant-replicas"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ivs-realtime_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon IVS Real-Time Streaming examples using AWS CLI: list-participant-replicas."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivs-realtime-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivs-realtime-code-examples-15.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivs-realtime-code-examples-17.md
---

# Amazon IVS Real-Time Streaming examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ivs-realtime_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon IVS Real-Time Streaming examples using AWS CLI: list-participant-replicas.

## list-participant-replicas

<a name="ivs-realtime_ListParticipantReplicas_cli_topic"></a>

The following code example shows how to use list-participant-replicas.

AWS CLI
To get a list of stage participant replicas
The following list-participant-replicas example lists all stage participants replicated from the specified source stage ARN (Amazon Resource Name) to another stage.

```
aws ivs-realtime list-participant-replicas \
    --source-stage-arn {{arn:aws:ivs:us-west-2:123456789012:stage/abcdABCDefgh}} \
    --participant-id {{abCDEf12GHIj}}
```
Output:

```
{
    "replicas": [
        {
            "sourceStageArn": "arn:aws:ivs:us-west-2:123456789012:stage/abcdABCDefgh",
            "participantId": "abCDEf12GHIj",
            "sourceSessionId": "st-a1b2c3d4e5f6g",
            "destinationStageArn": "arn:aws:ivs:us-west-2:123456789111:stage/ABCDabcdefgh",
            "destinationSessionId": "st-b1c2d3e4f5g6a",
            "replicationState": "ACTIVE"
        }
    ]
}
```
For more information, see [IVS Participant Replication](https://docs.aws.amazon.com/ivs/latest/RealTimeUserGuide/rt-participant-replication.html) in the *Amazon IVS Real-Time Streaming User Guide*.
+  For API details, see [ListParticipantReplicas](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivs-realtime/list-participant-replicas.html) in *AWS CLI Command Reference*.

## list-participants

<a name="ivs-realtime_ListParticipants_cli_topic"></a>

The following code example shows how to use list-participants.

AWS CLI
Example 1: To get a list of stage participants
The following list-participants example lists all participants for a specified session ID of a specified stage ARN (Amazon Resource Name).

```
aws ivs-realtime list-participants \
    --stage-arn {{arn:aws:ivs:us-west-2:123456789012:stage/abcdABCDefgh}} \
    --session-id {{st-a1b2c3d4e5f6g}}
```
Output:

```
{
    "participants": [
        {
            "firstJoinTime": "2023-04-26T20:30:34+00:00",
            "participantId": "abCDEf12GHIj",
            "published": true,
            "recordingState": "STOPPED",
            "state": "DISCONNECTED",
            "userId": ""
        }
    ]
}
```
For more information, see [Enabling Multiple Hosts on an Amazon IVS Stream](https://docs.aws.amazon.com/ivs/latest/LowLatencyUserGuide/multiple-hosts.html) in the *Amazon IVS Low-Latency Streaming User Guide*.
Example 2: To get a list of stage participants, when a participant has been replicated to another stage
The following list-participants example lists all participants for a specified session ID of a specified stage ARN (Amazon Resource Name), when a participant has been replicated to another stage.

```
aws ivs-realtime list-participants \
    --stage-arn {{arn:aws:ivs:us-west-2:123456789012:stage/abcdABCDefgh}} \
    --session-id {{st-a1b2c3d4e5f6g}}
```
Output:

## list-participants (cont. 1)

```
{
    "participants": [
        {
            "firstJoinTime": "2023-04-26T20:30:34+00:00",
            "participantId": "abCDEf12GHIj",
            "published": true,
            "recordingState": "STOPPED",
            "state": "DISCONNECTED",
            "userId": "",
            "replicationState": "ACTIVE",
            "replicationType": "SOURCE",
            "sourceStageArn": "",
            "sourceSessionId": ""
        }
    ]
}
```
For more information, see [Enabling Multiple Hosts on an Amazon IVS Stream](https://docs.aws.amazon.com/ivs/latest/LowLatencyUserGuide/multiple-hosts.html) in the *Amazon IVS Low-Latency Streaming User Guide*.
Example 3: To get a list of stage participants, when a participant has been replicated from another stage
The following list-participants example lists all participants for a specified session ID of a specified stage ARN (Amazon Resource Name), when a participant has been replicated from another stage.

```
aws ivs-realtime list-participants \
    --stage-arn {{arn:aws:ivs:us-west-2:123456789012:stage/abcdABCDefgh}} \
    --session-id {{st-a1b2c3d4e5f6g}}
```
Output:
