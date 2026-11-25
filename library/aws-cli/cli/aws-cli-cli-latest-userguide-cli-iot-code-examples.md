---
title: "AWS IoT examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-2.md
---

# AWS IoT examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with AWS IoT.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## accept-certificate-transfer

<a name="iot_AcceptCertificateTransfer_cli_topic"></a>

The following code example shows how to use accept-certificate-transfer.

AWS CLI
To accept a device certificate transferred from a different AWS account
The following accept-certificate-transfer example accepts a device certificate transferred from another AWS account. The certificate is identified by its ID.

```
aws iot accept-certificate-transfer \
    --certificate-id {{488b6a7f2acdeb00a77384e63c4e40b18bEXAMPLEe57b7272ba44c45e3448142}}
```
This command produces no output.
For more information, see [Transfer a certificate to another account](https://docs.aws.amazon.com/iot/latest/developerguide/transfer-cert.html) in the *AWS IoT Core Developer Guide*.
+  For API details, see [AcceptCertificateTransfer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/accept-certificate-transfer.html) in *AWS CLI Command Reference*.

## add-thing-to-billing-group

<a name="iot_AddThingToBillingGroup_cli_topic"></a>

The following code example shows how to use add-thing-to-billing-group.

AWS CLI
Example 1: To add a thing by name to a billing group
The following add-thing-to-billing-group example adds the thing named MyLightBulb to the billing group named GroupOne.

```
aws iot add-thing-to-billing-group \
    --billing-group-name {{GroupOne}} \
    --thing-name {{MyLightBulb}}
```
This command produces no output.
Example 2: To add a thing by ARN to a billing group
The following add-thing-to-billing-group example adds a thing with a specified ARN to a billing group with the specified ARN. Specifying an ARN is helpful if you work with multiple AWS Regions or accounts. It can help ensure that you are adding to the right Region and account.

```
aws iot add-thing-to-billing-group \
    --billing-group-arn {{"arn:aws:iot:us-west-2:123456789012:billinggroup/GroupOne"}} \
    --thing-arn {{"arn:aws:iot:us-west-2:123456789012:thing/MyOtherLightBulb"}}
```
This command produces no output.
For more information, see [Billing Groups](https://docs.aws.amazon.com/iot/latest/developerguide/tagging-iot-billing-groups.html) in the *AWS IoT Developers Guide*.
+  For API details, see [AddThingToBillingGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/add-thing-to-billing-group.html) in *AWS CLI Command Reference*.

## add-thing-to-thing-group

<a name="iot_AddThingToThingGroup_cli_topic"></a>

The following code example shows how to use add-thing-to-thing-group.

AWS CLI
To add a thing to a group
The following add-thing-to-thing-group example adds the specified thing to the specified thing group.

```
aws iot add-thing-to-thing-group \
    --thing-name {{MyLightBulb}} \
    --thing-group-name {{LightBulbs}}
```
This command produces no output.
For more information, see [Thing Groups](https://docs.aws.amazon.com/iot/latest/developerguide/thing-groups.html) in the *AWS IoT Developers Guide*.
+  For API details, see [AddThingToThingGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/add-thing-to-thing-group.html) in *AWS CLI Command Reference*.
