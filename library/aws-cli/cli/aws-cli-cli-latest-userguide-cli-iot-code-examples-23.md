---
title: "AWS IoT examples using AWS CLI: delete-thing-group"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT examples using AWS CLI: delete-thing-group."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-22.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-24.md
---

# AWS IoT examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT examples using AWS CLI: delete-thing-group.

## delete-thing-group

<a name="iot_DeleteThingGroup_cli_topic"></a>

The following code example shows how to use delete-thing-group.

AWS CLI
To delete a thing group
The following delete-thing-group example deletes the specified thing group. You cannot delete a thing group if it contains child thing groups.

```
aws iot delete-thing-group \
    --thing-group-name {{DefectiveBulbs}}
```
This command produces no output.
For more information, see [Thing Groups](https://docs.aws.amazon.com/iot/latest/developerguide/thing-groups.html) in the *AWS IoT Developers Guide*.
+  For API details, see [DeleteThingGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/delete-thing-group.html) in *AWS CLI Command Reference*.

## delete-thing-type

<a name="iot_DeleteThingType_cli_topic"></a>

The following code example shows how to use delete-thing-type.

AWS CLI
Example 1: To delete a thing type
The following delete-thing-type example deletes a deprecated thing type.

```
aws iot delete-thing-type \
    --thing-type-name {{"obsoleteThingType"}}
```
This command produces no output.
For more information, see [Thing Types](https://docs.aws.amazon.com/iot/latest/developerguide/thing-types.html) in the *AWS IoT Developers Guide*.
+  For API details, see [DeleteThingType](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/delete-thing-type.html) in *AWS CLI Command Reference*.

## delete-thing

<a name="iot_DeleteThing_cli_topic"></a>

The following code example shows how to use delete-thing.

AWS CLI
To display detailed information about a thing
The following delete-thing example deletes a thing from the AWS IoT registry for your AWS account.

```
aws iot delete-thing \
    --thing-name {{"FourthBulb"}}
```
This command produces no output.
For more information, see [How to Manage Things with the Registry](https://docs.aws.amazon.com/iot/latest/developerguide/thing-registry.html) in the *AWS IoT Developers Guide*.
+  For API details, see [DeleteThing](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/delete-thing.html) in *AWS CLI Command Reference*.

## delete-topic-rule-destination

<a name="iot_DeleteTopicRuleDestination_cli_topic"></a>

The following code example shows how to use delete-topic-rule-destination.

AWS CLI
To delete a topic rule destination
The following delete-topic-rule-destination example deletes the specified topic rule destination.

```
aws iot delete-topic-rule-destination \
    --arn {{"arn:aws:iot:us-west-2:123456789012:ruledestination/http/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
This command produces no output.
For more information, see [Disabling and deleting an HTTP action destination](https://docs.aws.amazon.com/iot/latest/developerguide/http-action-destination.html#http-action-destination-deleting) in the *AWS IoT Developer Guide*.
+  For API details, see [DeleteTopicRuleDestination](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/delete-topic-rule-destination.html) in *AWS CLI Command Reference*.

## delete-topic-rule

<a name="iot_DeleteTopicRule_cli_topic"></a>

The following code example shows how to use delete-topic-rule.

AWS CLI
To delete a rule
The following delete-topic-rule example deletes the specified rule.

```
aws iot delete-topic-rule \
    --rule-name {{"LowMoistureRule"}}
```
This command produces no output.
For more information, see [Deleting a rule](https://docs.aws.amazon.com/iot/latest/developerguide/iot-managae-rule.html#iot-delete-rule) in the *AWS IoT Developers Guide*.
+  For API details, see [DeleteTopicRule](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/delete-topic-rule.html) in *AWS CLI Command Reference*.
