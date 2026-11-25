---
title: "Amazon SNS examples using AWS CLI: set-sms-attributes"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_sns_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon SNS examples using AWS CLI: set-sms-attributes."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sns-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sns-code-examples-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sns-code-examples-10.md
---

# Amazon SNS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_sns_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon SNS examples using AWS CLI: set-sms-attributes.

## set-sms-attributes

<a name="sns_SetSMSAttributes_cli_topic"></a>

The following code example shows how to use set-sms-attributes.

AWS CLI
To set SMS message attributes
The following set-sms-attributes example sets the default sender ID for SMS messages to MyName.

```
aws sns set-sms-attributes \
    --attributes {{DefaultSenderID=MyName}}
```
This command produces no output.
For more information, see [Setting SMS messaging preferences in Amazon SNS](https://docs.aws.amazon.com/sns/latest/dg/sms_preferences.html) in the *Amazon Simple Notification Service Developer Guide*.
+  For API details, see [SetSMSAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sns/set-sms-attributes.html) in *AWS CLI Command Reference*.

## set-subscription-attributes

<a name="sns_SetSubscriptionAttributes_cli_topic"></a>

The following code example shows how to use set-subscription-attributes.

AWS CLI
To set subscription attributes
The following set-subscription-attributes example sets the RawMessageDelivery attribute to an SQS subscription.

```
aws sns set-subscription-attributes \
    --subscription-arn {{arn:aws:sns:us-west-2:123456789012:mytopic:a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --attribute-name {{RawMessageDelivery}} \
    --attribute-value {{true}}
```
This command produces no output.
For more information, see [Amazon SNS raw message delivery](https://docs.aws.amazon.com/sns/latest/dg/sns-large-payload-raw-message-delivery.html) in the *Amazon Simple Notification Service Developer Guide*.
The following set-subscription-attributes example sets a FilterPolicy attribute to an SQS subscription.

```
aws sns set-subscription-attributes \
    --subscription-arn {{arn:aws:sns:us-west-2:123456789012:mytopic:a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --attribute-name {{FilterPolicy}} \
    --attribute-value "{ \"anyMandatoryKey\": [\"any\", \"of\", \"these\"] }"
```
This command produces no output.
For more information, see [Amazon SNS subscription filter policies](https://docs.aws.amazon.com/sns/latest/dg/sns-subscription-filter-policies.html) in the *Amazon Simple Notification Service Developer Guide*.
The following set-subscription-attributes example removes the FilterPolicy attribute from an SQS subscription.

## set-subscription-attributes (cont. 1)

```
aws sns set-subscription-attributes \
    --subscription-arn {{arn:aws:sns:us-west-2:123456789012:mytopic:a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --attribute-name {{FilterPolicy}} \
    --attribute-value {{"{}"}}
```
This command produces no output.
For more information, see [Amazon SNS subscription filter policies](https://docs.aws.amazon.com/sns/latest/dg/sns-subscription-filter-policies.html) in the *Amazon Simple Notification Service Developer Guide*.
+  For API details, see [SetSubscriptionAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sns/set-subscription-attributes.html) in *AWS CLI Command Reference*.

## set-topic-attributes

<a name="sns_SetTopicAttributes_cli_topic"></a>

The following code example shows how to use set-topic-attributes.

AWS CLI
To set an attribute for a topic
The following set-topic-attributes example sets the DisplayName attribute for the specified topic.

```
aws sns set-topic-attributes \
    --topic-arn {{arn:aws:sns:us-west-2:123456789012:MyTopic}} \
    --attribute-name {{DisplayName}} \
    --attribute-value {{MyTopicDisplayName}}
```
This command produces no output.
For more information, see [Creating an Amazon SNS topic](https://docs.aws.amazon.com/sns/latest/dg/sns-create-topic.html) in the *Amazon Simple Notification Service Developer Guide*.
+  For API details, see [SetTopicAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sns/set-topic-attributes.html) in *AWS CLI Command Reference*.
