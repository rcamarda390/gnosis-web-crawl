---
title: "Kinesis examples using AWS CLI: list-streams"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_kinesis_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Kinesis examples using AWS CLI: list-streams."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kinesis-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kinesis-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kinesis-code-examples-7.md
---

# Kinesis examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_kinesis_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Kinesis examples using AWS CLI: list-streams.

## list-streams

<a name="kinesis_ListStreams_cli_topic"></a>

The following code example shows how to use list-streams.

AWS CLI
To list data streams
The following list-streams example lists all active data streams in the current account and region.

```
aws kinesis list-streams
```
Output:

```
{
    "StreamNames": [
        "samplestream",
        "samplestream1"
    ]
}
```
For more information, see [Listing Streams](https://docs.aws.amazon.com/streams/latest/dev/kinesis-using-sdk-java-list-streams.html) in the *Amazon Kinesis Data Streams Developer Guide*.
+  For API details, see [ListStreams](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kinesis/list-streams.html) in *AWS CLI Command Reference*.

## list-tags-for-stream

<a name="kinesis_ListTagsForStream_cli_topic"></a>

The following code example shows how to use list-tags-for-stream.

AWS CLI
To list tags for a data stream
The following list-tags-for-stream example lists the tags attached to the specified data stream.

```
aws kinesis list-tags-for-stream \
    --stream-name {{samplestream}}
```
Output:

```
{
    "Tags": [
        {
            "Key": "samplekey",
            "Value": "example"
        }
    ],
    "HasMoreTags": false
}
```
For more information, see [Tagging Your Streams](https://docs.aws.amazon.com/streams/latest/dev/tagging.html) in the *Amazon Kinesis Data Streams Developer Guide*.
+  For API details, see [ListTagsForStream](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kinesis/list-tags-for-stream.html) in *AWS CLI Command Reference*.

## merge-shards

<a name="kinesis_MergeShards_cli_topic"></a>

The following code example shows how to use merge-shards.

AWS CLI
To merge shards
The following merge-shards example merges two adjacent shards with IDs of shardId-000000000000 and shardId-000000000001 in the specified data stream and combines them into a single shard.

```
aws kinesis merge-shards \
    --stream-name {{samplestream}} \
    --shard-to-merge {{shardId-000000000000}} \
    --adjacent-shard-to-merge {{shardId-000000000001}}
```
This command produces no output.
For more information, see [Merging Two Shards](https://docs.aws.amazon.com/streams/latest/dev/kinesis-using-sdk-java-resharding-merge.html) in the *Amazon Kinesis Data Streams Developer Guide*.
+  For API details, see [MergeShards](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kinesis/merge-shards.html) in *AWS CLI Command Reference*.

## put-record

<a name="kinesis_PutRecord_cli_topic"></a>

The following code example shows how to use put-record.

AWS CLI
To write a record into a data stream
The following put-record example writes a single data record into the specified data stream using the specified partition key.

```
aws kinesis put-record \
    --stream-name {{samplestream}} \
    --data {{sampledatarecord}} \
    --partition-key {{samplepartitionkey}}
```
Output:

```
{
    "ShardId": "shardId-000000000009",
    "SequenceNumber": "49600902273357540915989931256901506243878407835297513618",
    "EncryptionType": "KMS"
}
```
For more information, see [Developing Producers Using the Amazon Kinesis Data Streams API with the AWS SDK for Java](https://docs.aws.amazon.com/streams/latest/dev/developing-producers-with-sdk.html) in the *Amazon Kinesis Data Streams Developer Guide*.
+  For API details, see [PutRecord](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kinesis/put-record.html) in *AWS CLI Command Reference*.
