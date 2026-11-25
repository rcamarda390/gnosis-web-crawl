---
title: "AWS IoT examples using AWS CLI: update-thing-groups-for-thing"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT examples using AWS CLI: update-thing-groups-for-thing."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-76.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-78.md
---

# AWS IoT examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT examples using AWS CLI: update-thing-groups-for-thing.

## update-thing-groups-for-thing

<a name="iot_UpdateThingGroupsForThing_cli_topic"></a>

The following code example shows how to use update-thing-groups-for-thing.

AWS CLI
To change the groups to which a thing belongs
The following update-thing-groups-for-thing example removes the thing named MyLightBulb from the group named DeadBulbs and adds it to the group named replaceableItems at the same time.

```
aws iot update-thing-groups-for-thing \
    --thing-name {{MyLightBulb}} \
    --thing-groups-to-add {{"replaceableItems"}} \
    --thing-groups-to-remove {{"DeadBulbs"}}
```
This command produces no output.
For more information, see [Thing Groups](https://docs.aws.amazon.com/iot/latest/developerguide/thing-groups.html) in the *AWS IoT Developer Guide*.
+  For API details, see [UpdateThingGroupsForThing](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/update-thing-groups-for-thing.html) in *AWS CLI Command Reference*.

## update-thing

<a name="iot_UpdateThing_cli_topic"></a>

The following code example shows how to use update-thing.

AWS CLI
To associate a thing with a thing type
The following update-thing example associates a thing in the AWS IoT registry with a thing type. When you make the association, you provide values for the attributes defined by the thing type.

```
aws iot update-thing \
    --thing-name {{"MyOtherLightBulb"}} \
    --thing-type-name {{"LightBulb"}} \
    --attribute-payload '{{{"attributes": {"wattage":"75", "model":"123"}}}}'
```
This command produces no output. Use the describe-thing command to see the result.
For more information, see [Thing Types](https://docs.aws.amazon.com/iot/latest/developerguide/thing-types.html) in the *AWS IoT Developers Guide*.
+  For API details, see [UpdateThing](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/update-thing.html) in *AWS CLI Command Reference*.

## update-topic-rule-destination

<a name="iot_UpdateTopicRuleDestination_cli_topic"></a>

The following code example shows how to use update-topic-rule-destination.

AWS CLI
Example 1: To enable a topic rule destination
The following update-topic-rule-destination example enables traffic to a topic rule destination.

```
aws iot update-topic-rule-destination \
    --arn {{"arn:aws:iot:us-west-2:123456789012:ruledestination/http/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --status {{ENABLED}}
```
This command produces no output.
For more information, see [Confirming HTTP action destinations](https://docs.aws.amazon.com/iot/latest/developerguide/http-action-destination.html#http-action-destination-confirming) in the *AWS IoT Developer Guide*.
Example 2: To disable a topic rule destination
The following update-topic-rule-destination example disables traffic to a topic rule destination.

```
aws iot update-topic-rule-destination \
    --arn {{"arn:aws:iot:us-west-2:123456789012:ruledestination/http/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --status {{DISABLED}}
```
This command produces no output.
For more information, see [Disabling and deleting an HTTP action destination](https://docs.aws.amazon.com/iot/latest/developerguide/http-action-destination.html#http-action-destination-deleting) in the *AWS IoT Developer Guide*.
Example 3: To send a new confirmation message
The following update-topic-rule-destination example sends a new confirmation message for a topic rule destination.

## update-topic-rule-destination (cont. 1)

```
aws iot update-topic-rule-destination \
    --arn {{"arn:aws:iot:us-west-2:123456789012:ruledestination/http/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --status {{IN_PROGRESS}}
```
This command produces no output.
For more information, see [Sending a new confirmation request](https://docs.aws.amazon.com/iot/latest/developerguide/http-action-destination.html#trigger-confirm) in the *AWS IoT Developer Guide*.
+  For API details, see [UpdateTopicRuleDestination](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/update-topic-rule-destination.html) in *AWS CLI Command Reference*.
