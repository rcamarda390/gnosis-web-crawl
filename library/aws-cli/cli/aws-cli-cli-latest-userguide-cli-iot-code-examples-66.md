---
title: "AWS IoT examples using AWS CLI: remove-thing-from-billing-group"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT examples using AWS CLI: remove-thing-from-billing-group."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-65.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-67.md
---

# AWS IoT examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT examples using AWS CLI: remove-thing-from-billing-group.

## remove-thing-from-billing-group

<a name="iot_RemoveThingFromBillingGroup_cli_topic"></a>

The following code example shows how to use remove-thing-from-billing-group.

AWS CLI
To remove a thing from a billing group
The following remove-thing-from-billing-group example removes the specified thing from a billing group.

```
aws iot remove-thing-from-billing-group \
    --billing-group-name {{GroupOne}} \
    --thing-name {{MyOtherLightBulb}}
```
This command produces no output.
For more information, see [Billing Groups](https://docs.aws.amazon.com/iot/latest/developerguide/tagging-iot-billing-groups.html) in the *AWS IoT Developers Guide*.
+  For API details, see [RemoveThingFromBillingGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/remove-thing-from-billing-group.html) in *AWS CLI Command Reference*.

## remove-thing-from-thing-group

<a name="iot_RemoveThingFromThingGroup_cli_topic"></a>

The following code example shows how to use remove-thing-from-thing-group.

AWS CLI
To remove a thing from a thing group
The following remove-thing-from-thing-group example removes the specified thing from a thing group.

```
aws iot remove-thing-from-thing-group \
    --thing-name {{bulb7}} \
    --thing-group-name {{DeadBulbs}}
```
This command produces no output.
For more information, see [Static thing groups](https://docs.aws.amazon.com/iot/latest/developerguide/thing-groups.html) in the *AWS IoT Core Developer Guide*.
+  For API details, see [RemoveThingFromThingGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/remove-thing-from-thing-group.html) in *AWS CLI Command Reference*.

## replace-topic-rule

<a name="iot_ReplaceTopicRule_cli_topic"></a>

The following code example shows how to use replace-topic-rule.

AWS CLI
To update a topic's rule definition
The following replace-topic-rule example updates the specified rule to send an SNS alert when soil moisture level readings are too low.

```
aws iot replace-topic-rule \
    --rule-name {{MyRPiLowMoistureAlertRule}} \
    --topic-rule-payload "{\"sql\": \"SELECT * FROM '$aws/things/MyRPi/shadow/update/accepted' WHERE state.reported.moisture = 'low'\", \"description\": \"Sends an alert when soil moisture level readings are too low.\",\"actions\": [{\"sns\":{\"targetArn\":\"arn:aws:sns:us-west-2:123456789012:MyRPiLowMoistureTopic\",\"roleArn\":\"arn:aws:iam::123456789012:role/service-role/MyRPiLowMoistureTopicRole\",\"messageFormat\": \"RAW\"}}],\"ruleDisabled\": false,\"awsIotSqlVersion\":\"2016-03-23\"}"
```
This command produces no output.
For more information, see [Creating an AWS IoT Rule](https://docs.aws.amazon.com/iot/latest/developerguide/iot-create-rule.html) in the *AWS IoT Developer Guide*.
+  For API details, see [ReplaceTopicRule](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/replace-topic-rule.html) in *AWS CLI Command Reference*.
