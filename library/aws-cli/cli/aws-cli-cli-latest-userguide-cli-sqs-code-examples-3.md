---
title: "Amazon SQS examples using AWS CLI: delete-message"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_sqs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon SQS examples using AWS CLI: delete-message."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sqs-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sqs-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sqs-code-examples-4.md
---

# Amazon SQS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_sqs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon SQS examples using AWS CLI: delete-message.

## delete-message

<a name="sqs_DeleteMessage_cli_topic"></a>

The following code example shows how to use delete-message.

AWS CLI
To delete a message
The following delete-message example deletes the specified message.

```
aws sqs delete-message \
    --queue-url {{https://sqs.us-west-2.amazonaws.com/80398EXAMPLE/MyQueue}} \
    --receipt-handle {{AQEBRXTo...q2doVA==}}
```
This command produces no output.
For more information, see [Receiving and deleting a message in Amazon SQS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/step-receive-delete-message.html) in the *Amazon Simple Queue Service Developer Guide*.
+  For API details, see [DeleteMessage](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sqs/delete-message.html) in *AWS CLI Command Reference*.

## delete-queue

<a name="sqs_DeleteQueue_cli_topic"></a>

The following code example shows how to use delete-queue.

AWS CLI
To delete a queue
The following delete-queue example deletes the specified queue.

```
aws sqs delete-queue \
    --queue-url {{https://sqs.us-west-2.amazonaws.com/80398EXAMPLE/MyNewerQueue}}
```
This command produces no output.
For more information, see [Deleting an Amazon SQS queue](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/step-delete-queue.html) in the *Amazon Simple Queue Service Developer Guide*.
+  For API details, see [DeleteQueue](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sqs/delete-queue.html) in *AWS CLI Command Reference*.

## get-queue-attributes

<a name="sqs_GetQueueAttributes_cli_topic"></a>

The following code example shows how to use get-queue-attributes.

AWS CLI
To get a queue's attributes
The following get-queue-attributes example gets all of the specified queue's attributes.

```
aws sqs get-queue-attributes \
    --queue-url {{https://sqs.us-west-2.amazonaws.com/80398EXAMPLE/MyQueue}} \
    --attribute-names {{All}}
```
Output:

```
{
    "Attributes": {
        "ApproximateNumberOfMessagesNotVisible": "0",
        "RedrivePolicy": "{\"deadLetterTargetArn\":\"arn:aws:sqs:us-west-2:80398EXAMPLE:MyDeadLetterQueue\",\"maxReceiveCount\":1000}",
        "MessageRetentionPeriod": "345600",
        "ApproximateNumberOfMessagesDelayed": "0",
        "MaximumMessageSize": "262144",
        "CreatedTimestamp": "1442426968",
        "ApproximateNumberOfMessages": "0",
        "ReceiveMessageWaitTimeSeconds": "0",
        "DelaySeconds": "0",
        "VisibilityTimeout": "30",
        "LastModifiedTimestamp": "1442426968",
        "QueueArn": "arn:aws:sqs:us-west-2:80398EXAMPLE:MyNewQueue"
    }
}
```
For more information, see [Configuring queue parameters using the Amazon SQS console](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-configure-queue-parameters.html) in the *Amazon Simple Queue Service Developer Guide*.
The following get-queue-attributes example gets only the specified queue's maximum message size and visibility timeout attributes.

```
aws sqs get-queue-attributes \
    --queue-url {{https://sqs.us-west-2.amazonaws.com/80398EXAMPLE/MyNewQueue}} \
    --attribute-names {{MaximumMessageSize}} {{VisibilityTimeout}}
```
Output:

## get-queue-attributes (cont. 1)

```
{
    "Attributes": {
        "VisibilityTimeout": "30",
        "MaximumMessageSize": "262144"
    }
}
```
For more information, see [Configuring queue parameters using the Amazon SQS console](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-configure-queue-parameters.html) in the *Amazon Simple Queue Service Developer Guide*.
+  For API details, see [GetQueueAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sqs/get-queue-attributes.html) in *AWS CLI Command Reference*.
