---
title: "Amazon SNS examples using AWS CLI: opt-in-phone-number"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_sns_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon SNS examples using AWS CLI: opt-in-phone-number."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sns-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sns-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sns-code-examples-8.md
---

# Amazon SNS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_sns_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon SNS examples using AWS CLI: opt-in-phone-number.

## opt-in-phone-number

<a name="sns_OptInPhoneNumber_cli_topic"></a>

The following code example shows how to use opt-in-phone-number.

AWS CLI
To opt-in for SMS messages
The following opt-in-phone-number example opts the specified phone number into receiving SMS messages.

```
aws sns opt-in-phone-number \
    --phone-number {{+15555550100}}
```
This command produces no output.
For more information, see [Managing Amazon SNS phone numbers and subscriptions](https://docs.aws.amazon.com/sns/latest/dg/sms_manage.html) in the *Amazon Simple Notification Service Developer Guide*.
+  For API details, see [OptInPhoneNumber](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sns/opt-in-phone-number.html) in *AWS CLI Command Reference*.

## publish

<a name="sns_Publish_cli_topic"></a>

The following code example shows how to use publish.

AWS CLI
Example 1: To publish a message to a topic
The following publish example publishes the specified message to the specified SNS topic. The message comes from a text file, which enables you to include line breaks.

```
aws sns publish \
    --topic-arn {{"arn:aws:sns:us-west-2:123456789012:my-topic"}} \
    --message {{file://message.txt}}
```
Contents of message.txt:

```
Hello World
Second Line
```
Output:

```
{
    "MessageId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Publishing an Amazon SNS message](https://docs.aws.amazon.com/sns/latest/dg/sns-publishing.html) in the *Amazon Simple Notification Service Developer Guide*.
Example 2: To publish an SMS message to a phone number
The following publish example publishes the message Hello world! to the phone number +1-555-555-0100.

```
aws sns publish \
    --message {{"Hello world!"}} \
    --phone-number {{+1-555-555-0100}}
```
Output:

```
{
    "MessageId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
}
```
For more information, see [Sending SMS messages using Amazon SNS](https://docs.aws.amazon.com/sns/latest/dg/sms_sending-overview.html) in the *Amazon Simple Notification Service Developer Guide*.
+  For API details, see [Publish](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sns/publish.html) in *AWS CLI Command Reference*.

## put-data-protection-policy

<a name="sns_PutDataProtectionPolicy_cli_topic"></a>

The following code example shows how to use put-data-protection-policy.

AWS CLI
Example 1: To deny publishers from publishing messages with CreditCardNumber
The following put-data-protection-policy example denies publishers from publishing messages with CreditCardNumber.

```
aws sns put-data-protection-policy \
    --resource-arn {{arn:aws:sns:us-west-2:123456789012:mytopic}} \
    --data-protection-policy "{\"Name\":\"data_protection_policy\",\"Description\":\"Example data protection policy\",\"Version\":\"2021-06-01\",\"Statement\":[{\"DataDirection\":\"Inbound\",\"Principal\":[\"*\"],\"DataIdentifier\":[\"arn:aws:dataprotection::aws:data-identifier/CreditCardNumber\"],\"Operation\":{\"Deny\":{}}}]}"
```
This command produces no output.
For more information, see [Understanding Amazon SNS data protection policies](https://docs.aws.amazon.com/sns/latest/dg/sns-message-data-protection-policies.html) in the *Amazon Simple Notification Service Developer Guide*.
Example 2: To load parameters from a file
The following put-data-protection-policy example loads parameters from a file.

```
aws sns put-data-protection-policy \
    --resource-arn {{arn:aws:sns:us-west-2:123456789012:MyTopic}} \
    --data-protection-policy {{file://policy.json}}
```
Contents of policy.json:
