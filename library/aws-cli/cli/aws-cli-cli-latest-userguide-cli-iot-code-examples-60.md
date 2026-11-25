---
title: "AWS IoT examples using AWS CLI: list-thing-types"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT examples using AWS CLI: list-thing-types."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-59.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-61.md
---

# AWS IoT examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT examples using AWS CLI: list-thing-types.

## list-thing-types

<a name="iot_ListThingTypes_cli_topic"></a>

The following code example shows how to use list-thing-types.

AWS CLI
To list the defined thing types
The following list-thing-types example displays a list of thing types defined in your AWS account.

```
aws iot list-thing-types
```
Output:

```
{
    "thingTypes": [
        {
            "thingTypeName": "LightBulb",
            "thingTypeArn": "arn:aws:iot:us-west-2:123456789012:thingtype/LightBulb",
            "thingTypeProperties": {
                "thingTypeDescription": "light bulb type",
                "searchableAttributes": [
                    "model",
                    "wattage"
                ]
            },
            "thingTypeMetadata": {
            "deprecated": false,
            "creationDate": 1559772562.498
            }
        }
    ]
}
```
For more information, see [Thing Types](https://docs.aws.amazon.com/iot/latest/developerguide/thing-types.html) in the *AWS IoT Developers Guide*.
+  For API details, see [ListThingTypes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/list-thing-types.html) in *AWS CLI Command Reference*.

## list-things-in-billing-group

<a name="iot_ListThingsInBillingGroup_cli_topic"></a>

The following code example shows how to use list-things-in-billing-group.

AWS CLI
To list the things in a billing group
The following list-things-in-billing-group example lists the things that are in the specified billing group.

```
aws iot list-things-in-billing-group \
    --billing-group-name {{GroupOne}}
```
Output:

```
{
    "things": [
        "MyOtherLightBulb",
        "MyLightBulb"
    ]
}
```
For more information, see [Billing Groups](https://docs.aws.amazon.com/iot/latest/developerguide/tagging-iot-billing-groups.html) in the *AWS IoT Developers Guide*.
+  For API details, see [ListThingsInBillingGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/list-things-in-billing-group.html) in *AWS CLI Command Reference*.

## list-things-in-thing-group

<a name="iot_ListThingsInThingGroup_cli_topic"></a>

The following code example shows how to use list-things-in-thing-group.

AWS CLI
To list the things that belong to a group
The following list-things-in-thing-group example lists the things that belong to the specified thing group.

```
aws iot list-things-in-thing-group \
    --thing-group-name {{LightBulbs}}
```
Output:

```
{
    "things": [
        "MyLightBulb"
    ]
}
```
For more information, see [Thing Groups](https://docs.aws.amazon.com/iot/latest/developerguide/thing-groups.html) in the *AWS IoT Developers Guide*.
+  For API details, see [ListThingsInThingGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/list-things-in-thing-group.html) in *AWS CLI Command Reference*.
