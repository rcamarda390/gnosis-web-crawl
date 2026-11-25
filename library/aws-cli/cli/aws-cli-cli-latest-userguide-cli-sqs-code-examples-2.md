---
title: "Amazon SQS examples using AWS CLI: change-message-visibility"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_sqs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon SQS examples using AWS CLI: change-message-visibility."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sqs-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sqs-code-examples-3.md
---

# Amazon SQS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_sqs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon SQS examples using AWS CLI: change-message-visibility.

## change-message-visibility

<a name="sqs_ChangeMessageVisibility_cli_topic"></a>

The following code example shows how to use change-message-visibility.

AWS CLI
To change a message's timeout visibility
The following change-message-visibility example changes the specified message's timeout visibility to 10 hours (10 hours \* 60 minutes \* 60 seconds).

```
aws sqs change-message-visibility \
    --queue-url {{https://sqs.us-west-2.amazonaws.com/80398EXAMPLE/MyQueue}} \
    --receipt-handle {{AQEBTpyI...t6HyQg==}} \
    --visibility-timeout {{36000}}
```
This command produces no output.
For more information, see [Amazon SQS visibility timeout](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html) in the *Amazon Simple Queue Service Developer Guide*.
+  For API details, see [ChangeMessageVisibility](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sqs/change-message-visibility.html) in *AWS CLI Command Reference*.

## create-queue

<a name="sqs_CreateQueue_cli_topic"></a>

The following code example shows how to use create-queue.

AWS CLI
To create a queue
The following create-queue example creates a queue with the specified name, sets the message retention period to 3 days (3 days \* 24 hours \* 60 minutes \* 60 seconds), and sets the queue's dead letter queue to the specified queue with a maximum receive count of 1,000 messages.

```
aws sqs create-queue \
    --queue-name {{MyQueue}} \
    --attributes {{file://create-queue.json}}
```
Contents of create-queue.json:

```
{
    "RedrivePolicy": "{\"deadLetterTargetArn\":\"arn:aws:sqs:us-west-2:80398EXAMPLE:MyDeadLetterQueue\",\"maxReceiveCount\":\"1000\"}",
    "MessageRetentionPeriod": "259200"
}
```
Output:

```
{
    "QueueUrl": "https://queue.amazonaws.com/80398EXAMPLE/MyQueue"
}
```
For more information, see [Using dead-letter queues in Amazon SQS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html) in the *Amazon Simple Queue Service Developer Guide*.
+  For API details, see [CreateQueue](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sqs/create-queue.html) in *AWS CLI Command Reference*.

## delete-message-batch

<a name="sqs_DeleteMessageBatch_cli_topic"></a>

The following code example shows how to use delete-message-batch.

AWS CLI
To delete multiple messages as a batch
The following delete-message-batch example deletes the specified messages.

```
aws sqs delete-message-batch \
    --queue-url {{https://sqs.us-west-2.amazonaws.com/80398EXAMPLE/MyQueue}} \
    --entries {{file://delete-message-batch.json}}
```
Contents of delete-message-batch.json:

```
[
    {
        "Id": "FirstMessage",
        "ReceiptHandle": "AQEB1mgl...Z4GuLw=="
    },
    {
        "Id": "SecondMessage",
        "ReceiptHandle": "AQEBLsYM...VQubAA=="
    }
]
```
Output:

```
{
    "Successful": [
        {
            "Id": "FirstMessage"
        },
        {
            "Id": "SecondMessage"
        }
    ]
}
```
For more information, see [Amazon SQS batch actions](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-batch-api-actions.html) in the *Amazon Simple Queue Service Developer Guide*.
+  For API details, see [DeleteMessageBatch](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sqs/delete-message-batch.html) in *AWS CLI Command Reference*.
