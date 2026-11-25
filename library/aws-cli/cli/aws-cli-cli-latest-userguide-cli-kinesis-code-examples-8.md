---
title: "Kinesis examples using AWS CLI: split-shard"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_kinesis_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Kinesis examples using AWS CLI: split-shard."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kinesis-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kinesis-code-examples-7.md
---

# Kinesis examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_kinesis_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Kinesis examples using AWS CLI: split-shard.

## split-shard

<a name="kinesis_SplitShard_cli_topic"></a>

The following code example shows how to use split-shard.

AWS CLI
To split shards
The following split-shard example splits the specified shard into two new shards using a new starting hash key of 10.

```
aws kinesis split-shard \
    --stream-name {{samplestream}} \
    --shard-to-split {{shardId-000000000000}} \
    --new-starting-hash-key {{10}}
```
This command produces no output.
For more information, see [Splitting a Shard](https://docs.aws.amazon.com/streams/latest/dev/kinesis-using-sdk-java-resharding-split.html) in the *Amazon Kinesis Data Streams Developer Guide*.
+  For API details, see [SplitShard](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kinesis/split-shard.html) in *AWS CLI Command Reference*.

## start-stream-encryption

<a name="kinesis_StartStreamEncryption_cli_topic"></a>

The following code example shows how to use start-stream-encryption.

AWS CLI
To enable data stream encryption
The following start-stream-encryption example enables server-side encryption for the specified stream, using the specified AWS KMS key.

```
aws kinesis start-stream-encryption \
    --encryption-type {{KMS}} \
    --key-id {{arn:aws:kms:us-west-2:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --stream-name {{samplestream}}
```
This command produces no output.
For more information, see [Data Protection in Amazon Kinesis Data Streams](https://docs.aws.amazon.com/streams/latest/dev/server-side-encryption.html) in the *Amazon Kinesis Data Streams Developer Guide*.
+  For API details, see [StartStreamEncryption](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kinesis/start-stream-encryption.html) in *AWS CLI Command Reference*.

## stop-stream-encryption

<a name="kinesis_StopStreamEncryption_cli_topic"></a>

The following code example shows how to use stop-stream-encryption.

AWS CLI
To disable data stream encryption
The following stop-stream-encryption example disables server-side encryption for the specified stream, using the specified AWS KMS key.

```
aws kinesis stop-stream-encryption \
    --encryption-type {{KMS}} \
    --key-id {{arn:aws:kms:us-west-2:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --stream-name {{samplestream}}
```
This command produces no output.
For more information, see [Data Protection in Amazon Kinesis Data Streams](https://docs.aws.amazon.com/streams/latest/dev/server-side-encryption.html) in the *Amazon Kinesis Data Streams Developer Guide*.
+  For API details, see [StopStreamEncryption](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kinesis/stop-stream-encryption.html) in *AWS CLI Command Reference*.

## update-shard-count

<a name="kinesis_UpdateShardCount_cli_topic"></a>

The following code example shows how to use update-shard-count.

AWS CLI
To update the shard count in a data stream
The following update-shard-count example updates the shard count of the specified data stream to 6. This example uses uniform scaling, which creates shards of equal size.

```
aws kinesis update-shard-count \
    --stream-name {{samplestream}} \
    --scaling-type {{UNIFORM_SCALING}} \
    --target-shard-count {{6}}
```
Output:

```
{
    "StreamName": "samplestream",
    "CurrentShardCount": 3,
    "TargetShardCount": 6
}
```
For more information, see [Resharding a Stream](https://docs.aws.amazon.com/streams/latest/dev/kinesis-using-sdk-java-resharding.html) in the *Amazon Kinesis Data Streams Developer Guide*.
+  For API details, see [UpdateShardCount](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kinesis/update-shard-count.html) in *AWS CLI Command Reference*.
