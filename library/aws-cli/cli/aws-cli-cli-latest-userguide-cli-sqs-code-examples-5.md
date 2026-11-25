---
title: "Amazon SQS examples using AWS CLI: list-queue-tags"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_sqs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon SQS examples using AWS CLI: list-queue-tags."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sqs-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sqs-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sqs-code-examples-6.md
---

# Amazon SQS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_sqs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon SQS examples using AWS CLI: list-queue-tags.

## list-queue-tags

<a name="sqs_ListQueueTags_cli_topic"></a>

The following code example shows how to use list-queue-tags.

AWS CLI
To list all cost allocation tags for a queue
The following list-queue-tags example displays all of the cost allocation tags associated with the specified queue.

```
aws sqs list-queue-tags \
    --queue-url {{https://sqs.us-west-2.amazonaws.com/123456789012/MyQueue}}
```
Output:

```
{
    "Tags": {
        "Team": "Alpha"
    }
}
```
For more information, see [Listing Cost Allocation Tags](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-queue-tags.html) in the *Amazon Simple Queue Service Developer Guide*.
+  For API details, see [ListQueueTags](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sqs/list-queue-tags.html) in *AWS CLI Command Reference*.

## list-queues

<a name="sqs_ListQueues_cli_topic"></a>

The following code example shows how to use list-queues.

AWS CLI
To list queues
The following list-queues example lists all queues.

```
aws sqs list-queues
```
Output:

```
{
    "QueueUrls": [
        "https://queue.amazonaws.com/80398EXAMPLE/MyDeadLetterQueue",
        "https://queue.amazonaws.com/80398EXAMPLE/MyQueue",
        "https://queue.amazonaws.com/80398EXAMPLE/MyOtherQueue",
        "https://queue.amazonaws.com/80398EXAMPLE/TestQueue1",
        "https://queue.amazonaws.com/80398EXAMPLE/TestQueue2"
    ]
}
```
For more information, see [Amazon SQS list queue pagination](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/list-all-queues-pagination.html) in the *Amazon Simple Queue Service Developer Guide*.
The following list-queues example lists only queues that start with "My".

```
aws sqs list-queues \
    --queue-name-prefix {{My}}
```
Output:

```
{
    "QueueUrls": [
        "https://queue.amazonaws.com/80398EXAMPLE/MyDeadLetterQueue",
        "https://queue.amazonaws.com/80398EXAMPLE/MyQueue",
        "https://queue.amazonaws.com/80398EXAMPLE/MyOtherQueue"
    ]
}
```
For more information, see [Amazon SQS list queue pagination](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/list-all-queues-pagination.html) in the *Amazon Simple Queue Service Developer Guide*.
+  For API details, see [ListQueues](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sqs/list-queues.html) in *AWS CLI Command Reference*.

## purge-queue

<a name="sqs_PurgeQueue_cli_topic"></a>

The following code example shows how to use purge-queue.

AWS CLI
To purge a queue
The following purge-queue example deletes all messages in the specified queue.

```
aws sqs purge-queue \
    --queue-url {{https://sqs.us-west-2.amazonaws.com/80398EXAMPLE/MyNewQueue}}
```
This command produces no output.
For more information, see [Purging messages from an queue using the Amazon SQS console](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-using-purge-queue.html) in the *Amazon Simple Queue Service Developer Guide*.
+  For API details, see [PurgeQueue](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sqs/purge-queue.html) in *AWS CLI Command Reference*.
