---
title: "Amazon IVS Real-Time Streaming examples using AWS CLI: delete-public-key"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ivs-realtime_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon IVS Real-Time Streaming examples using AWS CLI: delete-public-key."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivs-realtime-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivs-realtime-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivs-realtime-code-examples-6.md
---

# Amazon IVS Real-Time Streaming examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ivs-realtime_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon IVS Real-Time Streaming examples using AWS CLI: delete-public-key.

## delete-public-key

<a name="ivs-realtime_DeletePublicKey_cli_topic"></a>

The following code example shows how to use delete-public-key.

AWS CLI
To delete a public key
The following delete-public-key example deletes the specified public key.

```
aws ivs-realtime delete-public-key \
    --arn {{arn:aws:ivs:us-west-2:123456789012:public-key/abcdABC1efg2}}
```
This command produces no output.
For more information, see [Distribute Participant Tokens](https://docs.aws.amazon.com/ivs/latest/RealTimeUserGuide/getting-started-distribute-tokens.html) in the *Amazon IVS Real-Time Streaming User Guide*.
+  For API details, see [DeletePublicKey](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivs-realtime/delete-public-key.html) in *AWS CLI Command Reference*.

## delete-stage

<a name="ivs-realtime_DeleteStage_cli_topic"></a>

The following code example shows how to use delete-stage.

AWS CLI
To delete a stage
The following delete-stage example deletes the specified stage.

```
aws ivs-realtime delete-stage \
    --arn {{arn:aws:ivs:us-west-2:123456789012:stage/abcdABCDefgh}}
```
This command produces no output.
For more information, see [Enabling Multiple Hosts on an Amazon IVS Stream](https://docs.aws.amazon.com/ivs/latest/userguide/multiple-hosts.html) in the *Amazon Interactive Video Service User Guide*.
+  For API details, see [DeleteStage](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivs-realtime/delete-stage.html) in *AWS CLI Command Reference*.

## delete-storage-configuration

<a name="ivs-realtime_DeleteStorageConfiguration_cli_topic"></a>

The following code example shows how to use delete-storage-configuration.

AWS CLI
To delete a composition storage configuration
The following delete-storage-configuration example deletes the composition storage configuration specified by the given ARN (Amazon Resource Name).

```
aws ivs-realtime delete-storage-configuration \
    --arn {{"arn:aws:ivs:us-west-2:123456789012:storage-configuration/ABabCDcdEFef"}}
```
This command produces no output.
For more information, see [Enabling Multiple Hosts on an Amazon IVS Stream](https://docs.aws.amazon.com/ivs/latest/LowLatencyUserGuide/multiple-hosts.html) in the *Amazon Interactive Video Service User Guide*.
+  For API details, see [DeleteStorageConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivs-realtime/delete-storage-configuration.html) in *AWS CLI Command Reference*.

## disconnect-participant

<a name="ivs-realtime_DisconnectParticipant_cli_topic"></a>

The following code example shows how to use disconnect-participant.

AWS CLI
To disconnect a stage participant
The following disconnect-participant example disconnects the specified participant from the specified stage.

```
aws ivs-realtime disconnect-participant \
    --stage-arn {{arn:aws:ivs:us-west-2:123456789012:stage/abcdABCDefgh}} \
    --participant-id {{ABCDEfghij01234KLMN5678}}
```
This command produces no output.
For more information, see [Enabling Multiple Hosts on an Amazon IVS Stream](https://docs.aws.amazon.com/ivs/latest/userguide/multiple-hosts.html) in the *Amazon Interactive Video Service User Guide*.
+  For API details, see [DisconnectParticipant](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivs-realtime/disconnect-participant.html) in *AWS CLI Command Reference*.

## get-composition

<a name="ivs-realtime_GetComposition_cli_topic"></a>

The following code example shows how to use get-composition.

AWS CLI
Example 1: To get a composition with default layout settings
The following get-composition example gets the composition for the ARN (Amazon Resource Name) specified.

```
aws ivs-realtime get-composition \
    --arn {{"arn:aws:ivs:us-west-2:123456789012:composition/abcdABCDefgh"}}
```
Output:
