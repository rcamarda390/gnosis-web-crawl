---
title: "Kinesis examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_kinesis_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Kinesis examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kinesis-code-examples-2.md
---

# Kinesis examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_kinesis_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Kinesis examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Kinesis.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## add-tags-to-stream

<a name="kinesis_AddTagsToStream_cli_topic"></a>

The following code example shows how to use add-tags-to-stream.

AWS CLI
To add tags to a data stream
The following add-tags-to-stream example assigns a tag with the key samplekey and value example to the specified stream.

```
aws kinesis add-tags-to-stream \
    --stream-name {{samplestream}} \
    --tags {{samplekey=example}}
```
This command produces no output.
For more information, see [Tagging Your Streams](https://docs.aws.amazon.com/streams/latest/dev/tagging.html) in the *Amazon Kinesis Data Streams Developer Guide*.
+  For API details, see [AddTagsToStream](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kinesis/add-tags-to-stream.html) in *AWS CLI Command Reference*.

## create-stream

<a name="kinesis_CreateStream_cli_topic"></a>

The following code example shows how to use create-stream.

AWS CLI
To create a data stream
The following create-stream example creates a data stream named samplestream with 3 shards.

```
aws kinesis create-stream \
    --stream-name {{samplestream}} \
    --shard-count {{3}}
```
This command produces no output.
For more information, see [Creating a Stream](https://docs.aws.amazon.com/streams/latest/dev/kinesis-using-sdk-java-create-stream.html) in the *Amazon Kinesis Data Streams Developer Guide*.
+  For API details, see [CreateStream](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kinesis/create-stream.html) in *AWS CLI Command Reference*.

## decrease-stream-retention-period

<a name="kinesis_DecreaseStreamRetentionPeriod_cli_topic"></a>

The following code example shows how to use decrease-stream-retention-period.

AWS CLI
To decrease data stream retention period
The following decrease-stream-retention-period example decreases the retention period (the length of time data records are accessible after they are added to the stream) of a stream named samplestream to 48 hours.

```
aws kinesis decrease-stream-retention-period \
    --stream-name {{samplestream}} \
    --retention-period-hours {{48}}
```
This command produces no output.
For more information, see [Changing the Data Retention Period](https://docs.aws.amazon.com/streams/latest/dev/kinesis-extended-retention.html) in the *Amazon Kinesis Data Streams Developer Guide*.
+  For API details, see [DecreaseStreamRetentionPeriod](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kinesis/decrease-stream-retention-period.html) in *AWS CLI Command Reference*.

## delete-stream

<a name="kinesis_DeleteStream_cli_topic"></a>

The following code example shows how to use delete-stream.

AWS CLI
To delete a data stream
The following delete-stream example deletes the specified data stream.

```
aws kinesis delete-stream \
    --stream-name {{samplestream}}
```
This command produces no output.
For more information, see [Deleting a Stream](https://docs.aws.amazon.com/streams/latest/dev/kinesis-using-sdk-java-delete-stream.html) in the *Amazon Kinesis Data Streams Developer Guide*.
+  For API details, see [DeleteStream](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kinesis/delete-stream.html) in *AWS CLI Command Reference*.
