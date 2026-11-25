---
title: "Amazon SNS examples using AWS CLI: put-data-protection-policy (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_sns_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon SNS examples using AWS CLI: put-data-protection-policy (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sns-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sns-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sns-code-examples-9.md
---

# Amazon SNS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_sns_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon SNS examples using AWS CLI: put-data-protection-policy (cont. 1).

## put-data-protection-policy (cont. 1)

```
{
    "Name": "data_protection_policy",
    "Description": "Example data protection policy",
    "Version": "2021-06-01",
    "Statement": [
        {
            "DataDirection": "Inbound",
            "Principal": [
                "*"
            ],
            "DataIdentifier": [
                "arn:aws:dataprotection::aws:data-identifier/CreditCardNumber"
            ],
            "Operation": {
                "Deny": {}
            }
        }
    ]
}
```
This command produces no output.
For more information, see [Understanding Amazon SNS data protection policies](https://docs.aws.amazon.com/sns/latest/dg/sns-message-data-protection-policies.html) in the *Amazon Simple Notification Service Developer Guide*.
+  For API details, see [PutDataProtectionPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sns/put-data-protection-policy.html) in *AWS CLI Command Reference*.

## remove-permission

<a name="sns_RemovePermission_cli_topic"></a>

The following code example shows how to use remove-permission.

AWS CLI
To remove a permission from a topic
The following remove-permission example removes the permission Publish-Permission from the specified topic.

```
aws sns remove-permission \
    --topic-arn {{arn:aws:sns:us-west-2:123456789012:MyTopic}} \
    --label {{Publish-Permission}}
```
This command produces no output.
For more information, see [Example cases for Amazon SNS access control](https://docs.aws.amazon.com/sns/latest/dg/sns-access-policy-use-cases.html) in the *Amazon Simple Notification Service Developer Guide*.
+  For API details, see [RemovePermission](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sns/remove-permission.html) in *AWS CLI Command Reference*.

## set-endpoint-attributes

<a name="sns_SetEndpointAttributes_cli_topic"></a>

The following code example shows how to use set-endpoint-attributes.

AWS CLI
To set endpoint attributes
The following set-endpoint-attributes example disables the specified platform application endpoint.

```
aws sns set-endpoint-attributes \
    --endpoint-arn {{arn:aws:sns:us-west-2:123456789012:endpoint/GCM/MyApplication/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --attributes {{Enabled=false}}
```
This command produces no output.
For more information, see [Setting up an Amazon SNS platform endpoint for mobile notifications](https://docs.aws.amazon.com/sns/latest/dg/mobile-platform-endpoint.html) in the *Amazon Simple Notification Service Developer Guide*.
+  For API details, see [SetEndpointAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sns/set-endpoint-attributes.html) in *AWS CLI Command Reference*.

## set-platform-application-attributes

<a name="sns_SetPlatformApplicationAttributes_cli_topic"></a>

The following code example shows how to use set-platform-application-attributes.

AWS CLI
To set platform application attributes
The following set-platform-application-attributes example sets the EventDeliveryFailure attribute for the specified platform application to the ARN of the specified Amazon SNS topic.

```
aws sns set-platform-application-attributes \
    --platform-application-arn {{arn:aws:sns:us-west-2:123456789012:app/GCM/MyApplication}} \
    --attributes {{EventDeliveryFailure=arn:aws:sns:us-west-2:123456789012:AnotherTopic}}
```
This command produces no output.
For more information, see [Amazon SNS mobile app attributes](https://docs.aws.amazon.com/sns/latest/dg/sns-msg-status.html) in the *Amazon Simple Notification Service Developer Guide*.
+  For API details, see [SetPlatformApplicationAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sns/set-platform-application-attributes.html) in *AWS CLI Command Reference*.
