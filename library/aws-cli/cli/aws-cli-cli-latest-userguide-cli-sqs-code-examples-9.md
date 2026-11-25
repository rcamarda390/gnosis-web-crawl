---
title: "Amazon SQS examples using AWS CLI: start-message-move-task"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_sqs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon SQS examples using AWS CLI: start-message-move-task."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sqs-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sqs-code-examples-8.md
---

# Amazon SQS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_sqs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon SQS examples using AWS CLI: start-message-move-task.

## start-message-move-task

<a name="sqs_StartMessageMoveTask_cli_topic"></a>

The following code example shows how to use start-message-move-task.

AWS CLI
Example 1: To start a message move task
The following start-message-move-task example starts a message move task to redrive messages from the specified dead-letter queue to the source queue.

```
aws sqs start-message-move-task \
    --source-arn {{arn:aws:sqs:us-west-2:80398EXAMPLE:MyQueue}}
```
Output:

```
{
    "TaskHandle": "AQEB6nR4...HzlvZQ=="
}
```
For more information, see [Learn how to configure a dead-letter queue redrive in Amazon SQS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-configure-dead-letter-queue-redrive.html) in the *Amazon SQS Developer Guide*.
Example 2: To start a message move task with a maximum rate
The following start-message-move-task example starts a message move task to redrive messages from the specified dead-letter queue to the specified destination queue at a maximum rate of 50 messages per second.

```
aws sqs start-message-move-task \
    --source-arn {{arn:aws:sqs:us-west-2:80398EXAMPLE:MyQueue1}} \
    --destination-arn {{arn:aws:sqs:us-west-2:80398EXAMPLE:MyQueue2}} \
    --max-number-of-messages-per-second {{50}}
```
Output:

```
{
    "TaskHandle": "AQEB6nR4...HzlvZQ=="
}
```
For more information, see [Amazon SQS API permissions: Actions and resource reference](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-api-permissions-reference.html) in the *Developer Guide*.
+  For API details, see [StartMessageMoveTask](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sqs/start-message-move-task.html) in *AWS CLI Command Reference*.

## tag-queue

<a name="sqs_TagQueue_cli_topic"></a>

The following code example shows how to use tag-queue.

AWS CLI
To add cost allocation tags to a queue
The following tag-queue example adds a cost allocation tag to the specified Amazon SQS queue.

```
aws sqs tag-queue \
    --queue-url {{https://sqs.us-west-2.amazonaws.com/123456789012/MyQueue}} \
    --tags {{Priority=Highest}}
```
This command produces no output.
For more information, see [Adding Cost Allocation Tags](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-queue-tags.html) in the *Amazon Simple Queue Service Developer Guide*.
+  For API details, see [TagQueue](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sqs/tag-queue.html) in *AWS CLI Command Reference*.

## untag-queue

<a name="sqs_UntagQueue_cli_topic"></a>

The following code example shows how to use untag-queue.

AWS CLI
To remove cost allocation tags from a queue
The following untag-queue example removes a cost allocation tag from the specified Amazon SQS queue.

```
aws sqs untag-queue \
    --queue-url {{https://sqs.us-west-2.amazonaws.com/123456789012/MyQueue}} \
    --tag-keys {{"Priority"}}
```
This command produces no output.
For more information, see [Adding Cost Allocation Tags](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-queue-tags.html) in the *Amazon Simple Queue Service Developer Guide*.
+  For API details, see [UntagQueue](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sqs/untag-queue.html) in *AWS CLI Command Reference*.
