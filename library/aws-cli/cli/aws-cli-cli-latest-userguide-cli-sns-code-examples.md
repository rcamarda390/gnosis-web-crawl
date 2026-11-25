---
title: "Amazon SNS examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_sns_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon SNS examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sns-code-examples-2.md
---

# Amazon SNS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_sns_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon SNS examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Amazon SNS.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

*Scenarios* are code examples that show you how to accomplish specific tasks by calling multiple functions within a service or combined with other AWS services.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions
+ Scenarios

## Actions

<a name="actions"></a>

## add-permission

<a name="sns_AddPermission_cli_topic"></a>

The following code example shows how to use add-permission.

AWS CLI
To add a permission to a topic
The following add-permission example adds the permission for AWS account 123456789111 to use the Publish action with the specified topic under AWS account 123456789012.

```
aws sns add-permission \
    --topic-arn {{arn:aws:sns:us-west-2:123456789012:MyTopic}} \
    --label {{Publish-Permission}} \
    --aws-account-id {{123456789111}} \
    --action-name {{Publish}}
```
This command produces no output.
For more information, see [Example cases for Amazon SNS access control](https://docs.aws.amazon.com/sns/latest/dg/sns-access-policy-use-cases.html) in the *Amazon Simple Notification Service Developer Guide*.
+  For API details, see [AddPermission](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sns/add-permission.html) in *AWS CLI Command Reference*.

## check-if-phone-number-is-opted-out

<a name="sns_CheckIfPhoneNumberIsOptedOut_cli_topic"></a>

The following code example shows how to use check-if-phone-number-is-opted-out.

AWS CLI
To check SMS message opt-out for a phone number
The following check-if-phone-number-is-opted-out example checks whether the specified phone number is opted out of receiving SMS messages from the current AWS account.

```
aws sns check-if-phone-number-is-opted-out \
    --phone-number {{+1555550100}}
```
Output:

```
{
    "isOptedOut": false
}
```
For more information, see [Managing Amazon SNS phone numbers and subscriptions](https://docs.aws.amazon.com/sns/latest/dg/sms_manage.html) in the *Amazon Simple Notification Service Developer Guide*.
+  For API details, see [CheckIfPhoneNumberIsOptedOut](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sns/check-if-phone-number-is-opted-out.html) in *AWS CLI Command Reference*.

## confirm-subscription

<a name="sns_ConfirmSubscription_cli_topic"></a>

The following code example shows how to use confirm-subscription.

AWS CLI
To confirm a subscription
The following confirm-subscription example completes the confirmation process started when you subscribed to an SNS topic named my-topic. The --token parameter comes from the confirmation message sent to the notification endpoint specified in the subscribe call.

```
aws sns confirm-subscription \
    --topic-arn {{arn:aws:sns:us-west-2:123456789012:my-topic}} \
    --token {{2336412f37fb687f5d51e6e241d7700ae02f7124d8268910b858cb4db727ceeb2474bb937929d3bdd7ce5d0cce19325d036bc858d3c217426bcafa9c501a2cace93b83f1dd3797627467553dc438a8c974119496fc3eff026eaa5d14472ded6f9a5c43aec62d83ef5f49109da7176391}}
```
Output:

```
{
    "SubscriptionArn": "arn:aws:sns:us-west-2:123456789012:my-topic:a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Creating a subscription to an Amazon SNS topic](https://docs.aws.amazon.com/sns/latest/dg/sns-create-subscribe-endpoint-to-topic.html) in the *Amazon Simple Notification Service Developer Guide*.
+  For API details, see [ConfirmSubscription](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sns/confirm-subscription.html) in *AWS CLI Command Reference*.
