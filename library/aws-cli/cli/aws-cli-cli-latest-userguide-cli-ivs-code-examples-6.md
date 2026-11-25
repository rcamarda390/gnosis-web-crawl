---
title: "Amazon IVS examples using AWS CLI: create-stream-key"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ivs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon IVS examples using AWS CLI: create-stream-key."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivs-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivs-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivs-code-examples-7.md
---

# Amazon IVS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ivs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon IVS examples using AWS CLI: create-stream-key.

## create-stream-key

<a name="ivs_CreateStreamKey_cli_topic"></a>

The following code example shows how to use create-stream-key.

AWS CLI
To create a stream key
The following create-stream-key example creates a stream key for a specified ARN (Amazon Resource Name).

```
aws ivs create-stream-key \
    --channel-arn {{arn:aws:ivs:us-west-2:123456789012:channel/abcdABCDefgh}}
```
Output:

```
{
    "streamKey": {
        "arn": "arn:aws:ivs:us-west-2:123456789012:stream-key/abcdABCDefgh",
        "value": "sk_us-west-2_abcdABCDefgh_567890abcdef",
        "channelArn": "arn:aws:ivs:us-west-2:123456789012:channel/abcdABCDefgh",
        "tags": {}
    }
}
```
For more information, see [Create a Channel](https://docs.aws.amazon.com/ivs/latest/LowLatencyUserGuide/getting-started-create-channel.html) in the *IVS Low-Latency User Guide*.
+  For API details, see [CreateStreamKey](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivs/create-stream-key.html) in *AWS CLI Command Reference*.

## delete-channel

<a name="ivs_DeleteChannel_cli_topic"></a>

The following code example shows how to use delete-channel.

AWS CLI
To delete a channel and its associated stream keys
The following delete-channel example deletes the channel with the specified ARN (Amazon Resource Name).

```
aws ivs delete-channel \
    --arn {{arn:aws:ivs:us-west-2:123456789012:channel/abcdABCDefgh}}
```
This command produces no output.
For more information, see [Create a Channel](https://docs.aws.amazon.com/ivs/latest/LowLatencyUserGuide/getting-started-create-channel.html) in the *IVS Low-Latency User Guide*.
+  For API details, see [DeleteChannel](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivs/delete-channel.html) in *AWS CLI Command Reference*.

## delete-playback-key-pair

<a name="ivs_DeletePlaybackKeyPair_cli_topic"></a>

The following code example shows how to use delete-playback-key-pair.

AWS CLI
To delete a specified playback key pair
The following delete-playback-key-pair example returns the fingerprint of the specified key pair.

```
aws ivs delete-playback-key-pair \
    --arn {{arn:aws:ivs:us-west-2:123456789012:playback-key/abcd1234efgh}}
```
This command produces no output.
For more information, see [Setting Up Private Channels](https://docs.aws.amazon.com/ivs/latest/userguide/private-channels.html) in the *Amazon Interactive Video Service User Guide*.
+  For API details, see [DeletePlaybackKeyPair](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivs/delete-playback-key-pair.html) in *AWS CLI Command Reference*.

## delete-playback-restriction-policy

<a name="ivs_DeletePlaybackRestrictionPolicy_cli_topic"></a>

The following code example shows how to use delete-playback-restriction-policy.

AWS CLI
To delete a playback restriction policy
The following delete-playback-restriction-policy example deletes the playback resriction policy with the specified policy ARN (Amazon Resource Name).

```
aws ivs delete-playback-restriction-policy \
    --arn {{"arn:aws:ivs:us-west-2:123456789012:playback-restriction-policy/ABcdef34ghIJ"}}
```
This command produces no output.
For more information, see [Undesired Content and Viewers](https://docs.aws.amazon.com/ivs/latest/LowLatencyUserGuide/undesired-content.html) in the *IVS Low-Latency User Guide*.
+  For API details, see [DeletePlaybackRestrictionPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivs/delete-playback-restriction-policy.html) in *AWS CLI Command Reference*.
