---
title: "Amazon SQS examples using AWS CLI: receive-message"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_sqs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon SQS examples using AWS CLI: receive-message."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sqs-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sqs-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sqs-code-examples-7.md
---

# Amazon SQS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_sqs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon SQS examples using AWS CLI: receive-message.

## receive-message

<a name="sqs_ReceiveMessage_cli_topic"></a>

The following code example shows how to use receive-message.

AWS CLI
To receive a message
The following receive-message example receives up to 10 available messages, returning all available attributes.

```
aws sqs receive-message \
    --queue-url {{https://sqs.us-west-2.amazonaws.com/80398EXAMPLE/MyQueue}} \
    --attribute-names {{All}} \
    --message-attribute-names {{All}} \
    --max-number-of-messages {{10}}
```
Output:

```
{
    "Messages": [
        {
            "Body": "My first message.",
            "ReceiptHandle": "AQEBzbVv...fqNzFw==",
            "MD5OfBody": "1000f835...a35411fa",
            "MD5OfMessageAttributes": "9424c491...26bc3ae7",
            "MessageId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "Attributes": {
                "ApproximateFirstReceiveTimestamp": "1442428276921",
                "SenderId": "AIDAIAZKMSNQ7TEXAMPLE",
                "ApproximateReceiveCount": "5",
                "SentTimestamp": "1442428276921"
            },
            "MessageAttributes": {
                "PostalCode": {
                    "DataType": "String",
                    "StringValue": "ABC123"
                },
                "City": {
                    "DataType": "String",
                    "StringValue": "Any City"
                }
            }
        }
    ]
}
```
The following receive-message example receives the next available message, returning only the SenderId and SentTimestamp attributes as well as the PostalCode message attribute.

```
aws sqs receive-message \
    --queue-url {{https://sqs.us-west-2.amazonaws.com/80398EXAMPLE/MyQueue}} \
    --attribute-names {{SenderId}} {{SentTimestamp}} \
    --message-attribute-names {{PostalCode}}
```
Output:

## receive-message (cont. 1)

```
{
    "Messages": [
        {
            "Body": "My first message.",
            "ReceiptHandle": "AQEB6nR4...HzlvZQ==",
            "MD5OfBody": "1000f835...a35411fa",
            "MD5OfMessageAttributes": "b8e89563...e088e74f",
            "MessageId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "Attributes": {
                "SenderId": "AIDAIAZKMSNQ7TEXAMPLE",
                "SentTimestamp": "1442428276921"
            },
            "MessageAttributes": {
                "PostalCode": {
                    "DataType": "String",
                    "StringValue": "ABC123"
                }
            }
        }
    ]
}
```
For more information, see [Receiving and deleting a message in Amazon SQS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/step-receive-delete-message.html) in the *Amazon Simple Queue Service Developer Guide*.
For more information, see [Receiving and deleting a message in Amazon SQS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/step-receive-delete-message.html) in the *Amazon Simple Queue Service Developer Guide*.
+  For API details, see [ReceiveMessage](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sqs/receive-message.html) in *AWS CLI Command Reference*.

## remove-permission

<a name="sqs_RemovePermission_cli_topic"></a>

The following code example shows how to use remove-permission.

AWS CLI
To remove a permission
The following remove-permission example removes the permission with the specified label from the specified queue.

```
aws sqs remove-permission \
    --queue-url {{https://sqs.us-west-2.amazonaws.com/80398EXAMPLE/MyQueue}} \
    --label {{SendMessagesFromMyQueue}}
```
This command produces no output.
For more information, see [Overview of managing access in Amazon SQS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-overview-of-managing-access.html) in the *Amazon Simple Queue Service Developer Guide*.
+  For API details, see [RemovePermission](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sqs/remove-permission.html) in *AWS CLI Command Reference*.
