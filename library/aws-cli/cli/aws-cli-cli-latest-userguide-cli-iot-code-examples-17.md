---
title: "AWS IoT examples using AWS CLI: create-thing"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT examples using AWS CLI: create-thing."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-16.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-18.md
---

# AWS IoT examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT examples using AWS CLI: create-thing.

## create-thing

<a name="iot_CreateThing_cli_topic"></a>

The following code example shows how to use create-thing.

AWS CLI
Example 1: To create a thing record in the registry
The following create-thing example creates an entry for a device in the AWS IoT thing registry.

```
aws iot create-thing \
    --thing-name {{SampleIoTThing}}
```
Output:

```
{
    "thingName": "SampleIoTThing",
    "thingArn": "arn:aws:iot:us-west-2: 123456789012:thing/SampleIoTThing",
    "thingId": " a1b2c3d4-5678-90ab-cdef-EXAMPLE11111 "
}
```
Example 2: To define a thing that is associated with a thing type
The following create-thing example create a thing that has the specified thing type and its attributes.

```
aws iot create-thing \
    --thing-name {{"MyLightBulb"}} \
    --thing-type-name {{"LightBulb"}} \
    --attribute-payload '{{{"attributes": {"wattage":"75", "model":"123"}}}}'
```
Output:

```
{
    "thingName": "MyLightBulb",
    "thingArn": "arn:aws:iot:us-west-2:123456789012:thing/MyLightBulb",
    "thingId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
}
```
For more information, see [How to Manage Things with the Registry](https://docs.aws.amazon.com/iot/latest/developerguide/thing-registry.html) and [Thing Types](https://docs.aws.amazon.com/iot/latest/developerguide/thing-types.html) in the *AWS IoT Developers Guide*.
+  For API details, see [CreateThing](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/create-thing.html) in *AWS CLI Command Reference*.

## create-topic-rule-destination

<a name="iot_CreateTopicRuleDestination_cli_topic"></a>

The following code example shows how to use create-topic-rule-destination.

AWS CLI
To create a topic rule destination
The following create-topic-rule-destination example creates a topic rule destination for an HTTP endpoint.

```
aws iot create-topic-rule-destination \
    --destination-configuration {{httpUrlConfiguration={confirmationUrl=https://example.com}}}
```
Output:

```
{
    "topicRuleDestination": {
        "arn": "arn:aws:iot:us-west-2:123456789012:ruledestination/http/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "status": "IN_PROGRESS",
        "statusReason": "Awaiting confirmation. Confirmation message sent on 2020-07-09T22:47:54.154Z; no response received from the endpoint.",
        "httpUrlProperties": {
            "confirmationUrl": "https://example.com"
        }
    }
}
```
For more information, see [Creating HTTP action destinations](https://docs.aws.amazon.com/iot/latest/developerguide/http-action-destination.html#http-action-destination-creating) in the *AWS IoT Developer Guide*.
+  For API details, see [CreateTopicRuleDestination](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/create-topic-rule-destination.html) in *AWS CLI Command Reference*.
