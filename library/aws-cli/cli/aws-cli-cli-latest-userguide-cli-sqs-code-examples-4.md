---
title: "Amazon SQS examples using AWS CLI: get-queue-url"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_sqs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon SQS examples using AWS CLI: get-queue-url."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sqs-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sqs-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sqs-code-examples-5.md
---

# Amazon SQS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_sqs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon SQS examples using AWS CLI: get-queue-url.

## get-queue-url

<a name="sqs_GetQueueUrl_cli_topic"></a>

The following code example shows how to use get-queue-url.

AWS CLI
To get a queue URL
The following get-queue-url example gets the specified queue's URL.

```
aws sqs get-queue-url \
    --queue-name {{MyQueue}}
```
Output:

```
{
    "QueueUrl": "https://queue.amazonaws.com/80398EXAMPLE/MyQueue"
}
```
For more information, see [Amazon SQS queue and message identifiers](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-queue-message-identifiers.html) in the *Amazon Simple Queue Service Developer Guide*.
+  For API details, see [GetQueueUrl](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sqs/get-queue-url.html) in *AWS CLI Command Reference*.

## list-dead-letter-source-queues

<a name="sqs_ListDeadLetterSourceQueues_cli_topic"></a>

The following code example shows how to use list-dead-letter-source-queues.

AWS CLI
To list dead letter source queues
The following list-dead-letter-source-queues example lists the queues that are associated with the specified dead letter source queue.

```
aws sqs list-dead-letter-source-queues \
    --queue-url {{https://sqs.us-west-2.amazonaws.com/80398EXAMPLE/MyDeadLetterQueue}}
```
Output:

```
{
    "queueUrls": [
        "https://queue.amazonaws.com/80398EXAMPLE/MyQueue",
        "https://queue.amazonaws.com/80398EXAMPLE/MyOtherQueue"
    ]
}
```
For more information, see [Using dead-letter queues in Amazon SQS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html) in the *Amazon Simple Queue Service Developer Guide*.
+  For API details, see [ListDeadLetterSourceQueues](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sqs/list-dead-letter-source-queues.html) in *AWS CLI Command Reference*.

## list-message-move-tasks

<a name="sqs_ListMessageMoveTasks_cli_topic"></a>

The following code example shows how to use list-message-move-tasks.

AWS CLI
To list the message move tasks
The following list-message-move-tasks example lists the 2 most recent message move tasks in the specified queue.

```
aws sqs list-message-move-tasks \
    --source-arn {{arn:aws:sqs:us-west-2:80398EXAMPLE:MyQueue}} \
    --max-results {{2}}
```
Output:

```
{
    "Results": [
        {
            "TaskHandle": "AQEB6nR4...HzlvZQ==",
            "Status": "RUNNING",
            "SourceArn": "arn:aws:sqs:us-west-2:80398EXAMPLE:MyQueue1",
            "DestinationArn": "arn:aws:sqs:us-west-2:80398EXAMPLE:MyQueue2",
            "MaxNumberOfMessagesPerSecond": 50,
            "ApproximateNumberOfMessagesMoved": 203,
            "ApproximateNumberOfMessagesToMove": 30,
            "StartedTimestamp": 1442428276921
        },

        {
            "Status": "COMPLETED",
            "SourceArn": "arn:aws:sqs:us-west-2:80398EXAMPLE:MyQueue1",
            "DestinationArn": "arn:aws:sqs:us-west-2:80398EXAMPLE:MyQueue2",
            "ApproximateNumberOfMessagesMoved": 29,
            "ApproximateNumberOfMessagesToMove": 0,
            "StartedTimestamp": 1342428272093
        }
    ]
}
```
For more information, see [Amazon SQS API permissions: Actions and resource reference](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-api-permissions-reference.html) in the *Developer Guide*.
+  For API details, see [ListMessageMoveTasks](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sqs/list-message-move-tasks.html) in *AWS CLI Command Reference*.
