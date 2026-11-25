---
title: "Kinesis examples using AWS CLI: deregister-stream-consumer"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_kinesis_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Kinesis examples using AWS CLI: deregister-stream-consumer."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kinesis-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kinesis-code-examples-3.md
---

# Kinesis examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_kinesis_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Kinesis examples using AWS CLI: deregister-stream-consumer.

## deregister-stream-consumer

<a name="kinesis_DeregisterStreamConsumer_cli_topic"></a>

The following code example shows how to use deregister-stream-consumer.

AWS CLI
To deregister a data stream consumer
The following deregister-stream-consumer example deregisters the specified consumer from the specified data stream.

```
aws kinesis deregister-stream-consumer \
    --stream-arn {{arn:aws:kinesis:us-west-2:123456789012:stream/samplestream}} \
    --consumer-name {{KinesisConsumerApplication}}
```
This command produces no output.
For more information, see [Developing Consumers with Enhanced Fan-Out Using the Kinesis Data Streams API](https://docs.aws.amazon.com/streams/latest/dev/building-enhanced-consumers-api.html) in the *Amazon Kinesis Data Streams Developer Guide*.
+  For API details, see [DeregisterStreamConsumer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kinesis/deregister-stream-consumer.html) in *AWS CLI Command Reference*.

## describe-limits

<a name="kinesis_DescribeLimits_cli_topic"></a>

The following code example shows how to use describe-limits.

AWS CLI
To describe shard limits
The following describe-limits example displays the shard limits and usage for the current AWS account.

```
aws kinesis describe-limits
```
Output:

```
{
    "ShardLimit": 500,
    "OpenShardCount": 29
}
```
For more information, see [Resharding a Stream](https://docs.aws.amazon.com/streams/latest/dev/kinesis-using-sdk-java-resharding.html) in the *Amazon Kinesis Data Streams Developer Guide*.
+  For API details, see [DescribeLimits](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kinesis/describe-limits.html) in *AWS CLI Command Reference*.

## describe-stream-consumer

<a name="kinesis_DescribeStreamConsumer_cli_topic"></a>

The following code example shows how to use describe-stream-consumer.

AWS CLI
To describe a data stream consumer
The following describe-stream-consumer example returns the description of the specified consumer, registered with the specified data stream.

```
aws kinesis describe-stream-consumer \
    --stream-arn {{arn:aws:kinesis:us-west-2:123456789012:stream/samplestream}} \
    --consumer-name {{KinesisConsumerApplication}}
```
Output:

```
{
    "ConsumerDescription": {
        "ConsumerName": "KinesisConsumerApplication",
        "ConsumerARN": "arn:aws:kinesis:us-west-2:123456789012:stream/samplestream/consumer/KinesisConsumerApplication:1572383852",
        "ConsumerStatus": "ACTIVE",
        "ConsumerCreationTimestamp": 1572383852.0,
        "StreamARN": "arn:aws:kinesis:us-west-2:123456789012:stream/samplestream"
    }
}
```
For more information, see [Reading Data from Amazon Kinesis Data Streams](https://docs.aws.amazon.com/streams/latest/dev/building-consumers.html) in the *Amazon Kinesis Data Streams Developer Guide*.
+  For API details, see [DescribeStreamConsumer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kinesis/describe-stream-consumer.html) in *AWS CLI Command Reference*.
