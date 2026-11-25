---
title: "Amazon SNS examples using AWS CLI: create-platform-application"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_sns_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon SNS examples using AWS CLI: create-platform-application."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sns-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sns-code-examples-3.md
---

# Amazon SNS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_sns_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon SNS examples using AWS CLI: create-platform-application.

## create-platform-application

<a name="sns_CreatePlatformApplication_cli_topic"></a>

The following code example shows how to use create-platform-application.

AWS CLI
To create a platform application
The following create-platform-application example creates a Google Firebase platform application using the specified platform credential.

```
aws sns create-platform-application \
    --name {{MyApplication}} \
    --platform {{GCM}} \
    --attributes {{PlatformCredential=EXAMPLEabcd12345jklm67890stuv12345bcdef}}
```
Output:

```
{
    "PlatformApplicationArn": "arn:aws:sns:us-west-2:123456789012:app/GCM/MyApplication"
}
```
For more information, see [Creating an Amazon SNS platform application](https://docs.aws.amazon.com/sns/latest/dg/mobile-push-send-register.html) in the *Amazon Simple Notification Service Developer Guide*.
+  For API details, see [CreatePlatformApplication](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sns/create-platform-application.html) in *AWS CLI Command Reference*.

## create-topic

<a name="sns_CreateTopic_cli_topic"></a>

The following code example shows how to use create-topic.

AWS CLI
To create an SNS topic
The following create-topic example creates an SNS topic named my-topic.

```
aws sns create-topic \
    --name {{my-topic}}
```
Output:

```
{
    "TopicArn": "arn:aws:sns:us-west-2:123456789012:my-topic"
}
```
For more information, see [Using the AWS Command Line Interface with Amazon SQS and Amazon SNS](https://docs.aws.amazon.com/cli/latest/userguide/cli-sqs-queue-sns-topic.html) in the *AWS Command Line Interface User Guide*.
+  For API details, see [CreateTopic](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sns/create-topic.html) in *AWS CLI Command Reference*.

## delete-endpoint

<a name="sns_DeleteEndpoint_cli_topic"></a>

The following code example shows how to use delete-endpoint.

AWS CLI
To delete a platform application endpoint
The following delete-endpoint example deletes the specified platform application endpoint.

```
aws sns delete-endpoint \
    --endpoint-arn {{arn:aws:sns:us-west-2:123456789012:endpoint/GCM/MyApplication/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output.
For more information, see [Setting up an Amazon SNS platform endpoint for mobile notifications](https://docs.aws.amazon.com/sns/latest/dg/mobile-platform-endpoint.html) in the *Amazon Simple Notification Service Developer Guide*.
+  For API details, see [DeleteEndpoint](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sns/delete-endpoint.html) in *AWS CLI Command Reference*.

## delete-platform-application

<a name="sns_DeletePlatformApplication_cli_topic"></a>

The following code example shows how to use delete-platform-application.

AWS CLI
To delete a platform application
The following delete-platform-application example deletes the specified platform application.

```
aws sns delete-platform-application \
    --platform-application-arn {{arn:aws:sns:us-west-2:123456789012:app/ADM/MyApplication}}
```
This command produces no output.
For more information, see [Creating an Amazon SNS platform application](https://docs.aws.amazon.com/sns/latest/dg/mobile-push-send-register.html) in the *Amazon Simple Notification Service Developer Guide*.
+  For API details, see [DeletePlatformApplication](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sns/delete-platform-application.html) in *AWS CLI Command Reference*.
