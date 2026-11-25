---
title: "Amazon SNS examples using AWS CLI: subscribe"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_sns_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon SNS examples using AWS CLI: subscribe."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sns-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sns-code-examples-9.md
---

# Amazon SNS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_sns_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon SNS examples using AWS CLI: subscribe.

## subscribe

<a name="sns_Subscribe_cli_topic"></a>

The following code example shows how to use subscribe.

AWS CLI
To subscribe to a topic
The following subscribe example subscribes an email address to the specified topic.

```
aws sns subscribe \
    --topic-arn {{arn:aws:sns:us-west-2:123456789012:my-topic}} \
    --protocol {{email}} \
    --notification-endpoint {{my-email@example.com}}
```
Output:

```
{
    "SubscriptionArn": "pending confirmation"
}
```
For more information, see [Amazon SNS email subscription setup and management](https://docs.aws.amazon.com/sns/latest/dg/sns-email-notifications.html) in the *Amazon Simple Notification Service Developer Guide*.
+  For API details, see [Subscribe](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sns/subscribe.html) in *AWS CLI Command Reference*.

## tag-resource

<a name="sns_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To add a tag to a topic
The following tag-resource example adds a metadata tag to the specified Amazon SNS topic.

```
aws sns tag-resource \
    --resource-arn {{arn:aws:sns:us-west-2:123456789012:MyTopic}} \
    --tags {{Key=Team,Value=Alpha}}
```
This command produces no output.
For more information, see [Amazon SNS topic tagging](https://docs.aws.amazon.com/sns/latest/dg/sns-tags.html) in the *Amazon Simple Notification Service Developer Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sns/tag-resource.html) in *AWS CLI Command Reference*.

## unsubscribe

<a name="sns_Unsubscribe_cli_topic"></a>

The following code example shows how to use unsubscribe.

AWS CLI
To unsubscribe from a topic
The following unsubscribe example deletes the specified subscription from a topic.

```
aws sns unsubscribe \
    --subscription-arn {{arn:aws:sns:us-west-2:0123456789012:my-topic:a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output.
For more information, see [Deleting an Amazon SNS topic and subscription](https://docs.aws.amazon.com/sns/latest/dg/sns-delete-subscription-topic.html) in the *Amazon Simple Notification Service Developer Guide*.
+  For API details, see [Unsubscribe](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sns/unsubscribe.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="sns_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove a tag from a topic
The following untag-resource example removes any tags with the specified keys from the specified Amazon SNS topic.

```
aws sns untag-resource \
    --resource-arn {{arn:aws:sns:us-west-2:123456789012:MyTopic}} \
    --tag-keys {{Team}}
```
This command produces no output.
For more information, see [Amazon SNS topic tagging](https://docs.aws.amazon.com/sns/latest/dg/sns-tags.html) in the *Amazon Simple Notification Service Developer Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sns/untag-resource.html) in *AWS CLI Command Reference*.

## Scenarios

<a name="scenarios"></a>

### Create a platform endpoint for push notifications
<a name="sns_CreatePlatformEndpoint_cli_topic"></a>

The following code example shows how to create a platform endpoint for Amazon SNS push notifications.

AWS CLI
To create a platform application endpoint
The following create-platform-endpoint example creates an endpoint for the specified platform application using the specified token.

```
aws sns create-platform-endpoint \
    --platform-application-arn {{arn:aws:sns:us-west-2:123456789012:app/GCM/MyApplication}} \
    --token {{EXAMPLE12345...}}
```
Output:

```
{
    "EndpointArn": "arn:aws:sns:us-west-2:1234567890:endpoint/GCM/MyApplication/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Setting up an Amazon SNS platform endpoint for mobile notifications](https://docs.aws.amazon.com/sns/latest/dg/mobile-platform-endpoint.html) in the *Amazon Simple Notification Service Developer Guide*.
