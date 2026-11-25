---
title: "Amazon SNS examples using AWS CLI: delete-topic"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_sns_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon SNS examples using AWS CLI: delete-topic."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sns-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sns-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sns-code-examples-4.md
---

# Amazon SNS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_sns_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon SNS examples using AWS CLI: delete-topic.

## delete-topic

<a name="sns_DeleteTopic_cli_topic"></a>

The following code example shows how to use delete-topic.

AWS CLI
To delete an SNS topic
The following delete-topic example deletes the specified SNS topic.

```
aws sns delete-topic \
    --topic-arn {{"arn:aws:sns:us-west-2:123456789012:my-topic"}}
```
This command produces no output.
For more information, see [Deleting an Amazon SNS topic and subscription](https://docs.aws.amazon.com/sns/latest/dg/sns-delete-subscription-topic.html) in the *Amazon Simple Notification Service Developer Guide*.
+  For API details, see [DeleteTopic](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sns/delete-topic.html) in *AWS CLI Command Reference*.

## get-endpoint-attributes

<a name="sns_GetEndpointAttributes_cli_topic"></a>

The following code example shows how to use get-endpoint-attributes.

AWS CLI
To list platform application endpoint attributes
The following get-endpoint-attributes example lists the attributes for the specified platform application endpoint.

```
aws sns get-endpoint-attributes \
    --endpoint-arn {{arn:aws:sns:us-west-2:123456789012:endpoint/GCM/MyApplication/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "Attributes": {
        "Enabled": "true",
        "Token": "EXAMPLE12345..."
    }
}
```
For more information, see [Setting up an Amazon SNS platform endpoint for mobile notifications](https://docs.aws.amazon.com/sns/latest/dg/mobile-platform-endpoint.html) in the *Amazon Simple Notification Service Developer Guide*.
+  For API details, see [GetEndpointAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sns/get-endpoint-attributes.html) in *AWS CLI Command Reference*.

## get-platform-application-attributes

<a name="sns_GetPlatformApplicationAttributes_cli_topic"></a>

The following code example shows how to use get-platform-application-attributes.

AWS CLI
To list the platform application attributes
The following get-platform-application-attributes example lists the attributes for the specified platform application.

```
aws sns get-platform-application-attributes \
    --platform-application-arn {{arn:aws:sns:us-west-2:123456789012:app/MPNS/MyApplication}}
```
Output:

```
{
    "Attributes": {
        "Enabled": "true",
        "SuccessFeedbackSampleRate": "100"
    }
}
```
For more information, see [Amazon SNS mobile app attributes](https://docs.aws.amazon.com/sns/latest/dg/sns-msg-status.html) in the *Amazon Simple Notification Service Developer Guide*.
+  For API details, see [GetPlatformApplicationAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sns/get-platform-application-attributes.html) in *AWS CLI Command Reference*.

## get-sms-attributes

<a name="sns_GetSMSAttributes_cli_topic"></a>

The following code example shows how to use get-sms-attributes.

AWS CLI
To list the default SMS message attributes
The following get-sms-attributes example lists the default attributes for sending SMS messages.

```
aws sns get-sms-attributes
```
Output:

```
{
    "attributes": {
        "DefaultSenderID": "MyName"
    }
}
```
For more information, see [Setting SMS messaging preferences in Amazon SNS](https://docs.aws.amazon.com/sns/latest/dg/sms_preferences.html) in the *Amazon Simple Notification Service Developer Guide*.
+  For API details, see [GetSMSAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sns/get-sms-attributes.html) in *AWS CLI Command Reference*.
