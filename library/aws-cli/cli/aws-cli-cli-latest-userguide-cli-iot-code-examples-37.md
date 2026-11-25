---
title: "AWS IoT examples using AWS CLI: detach-policy"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT examples using AWS CLI: detach-policy."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-36.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-38.md
---

# AWS IoT examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT examples using AWS CLI: detach-policy.

## detach-policy

<a name="iot_DetachPolicy_cli_topic"></a>

The following code example shows how to use detach-policy.

AWS CLI
Example 1: To detach an AWS IoT policy from a thing group
The following detach-policy example detaches the specified policy from a thing group and, by extension, from all things in that group and any of the group's child groups.

```
aws iot detach-policy \
    --target {{"arn:aws:iot:us-west-2:123456789012:thinggroup/LightBulbs"}} \
    --policy-name {{"MyFirstGroup_Core-policy"}}
```
This command produces no output.
For more information, see [Thing Groups](https://docs.aws.amazon.com/iot/latest/developerguide/thing-groups.html) in the *AWS IoT Developers Guide*.
Example 2: To detach an AWS IoT policy from a device certificate
The following detach-policy example detaches the TemperatureSensorPolicy policy from a device certificate identified by ARN.

```
aws iot detach-policy \
    --policy-name {{TemperatureSensorPolicy}} \
    --target {{arn:aws:iot:us-west-2:123456789012:cert/488b6a7f2acdeb00a77384e63c4e40b18b1b3caaae57b7272ba44c45e3448142}}
```
This command produces no output.
+  For API details, see [DetachPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/detach-policy.html) in *AWS CLI Command Reference*.

## detach-security-profile

<a name="iot_DetachSecurityProfile_cli_topic"></a>

The following code example shows how to use detach-security-profile.

AWS CLI
To disassociate a security profile from a target
The following detach-security-profile example removes the association between the AWS IoT Device Defender security profile named Testprofile and the all registered things target.

```
aws iot detach-security-profile \
    --security-profile-name {{Testprofile}} \
    --security-profile-target-arn {{"arn:aws:iot:us-west-2:123456789012:all/registered-things"}}
```
This command produces no output.
For more information, see [Detect Commands](https://docs.aws.amazon.com/iot/latest/developerguide/DetectCommands.html) in the *AWS IoT Developer Guide*.
+  For API details, see [DetachSecurityProfile](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/detach-security-profile.html) in *AWS CLI Command Reference*.

## detach-thing-principal

<a name="iot_DetachThingPrincipal_cli_topic"></a>

The following code example shows how to use detach-thing-principal.

AWS CLI
To detach a certificate/principal from a thing
The following detach-thing-principal example removes a certificate that represents a principal from the specified thing.

```
aws iot detach-thing-principal \
    --thing-name {{"MyLightBulb"}} \
    --principal {{"arn:aws:iot:us-west-2:123456789012:cert/604c48437a57b7d5fc5d137c5be75011c6ee67c9a6943683a1acb4b1626bac36"}}
```
This command produces no output.
For more information, see [How to Manage Things with the Registry](https://docs.aws.amazon.com/iot/latest/developerguide/thing-registry.html) in the *AWS IoT Developers Guide*.
+  For API details, see [DetachThingPrincipal](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/detach-thing-principal.html) in *AWS CLI Command Reference*.

## disable-topic-rule

<a name="iot_DisableTopicRule_cli_topic"></a>

The following code example shows how to use disable-topic-rule.

AWS CLI
To disable a topic rule
The following disable-topic-rule example disables the specified topic rule.

```
aws iot disable-topic-rule \
    --rule-name {{"MyPlantPiMoistureAlertRule"}}
```
This command produces no output.
For more information, see [Viewing a rule](https://docs.aws.amazon.com/iot/latest/developerguide/iot-managae-rule.html#iot-view-rules) in the *AWS IoT Developer Guide*.
+  For API details, see [DisableTopicRule](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/disable-topic-rule.html) in *AWS CLI Command Reference*.
