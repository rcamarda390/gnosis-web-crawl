---
title: "AWS IoT examples using AWS CLI: describe-thing-group"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT examples using AWS CLI: describe-thing-group."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-35.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-37.md
---

# AWS IoT examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT examples using AWS CLI: describe-thing-group.

## describe-thing-group

<a name="iot_DescribeThingGroup_cli_topic"></a>

The following code example shows how to use describe-thing-group.

AWS CLI
To get information about a thing group
The following describe-thing-group example gets information about the thing group named HalogenBulbs.

```
aws iot describe-thing-group \
    --thing-group-name {{HalogenBulbs}}
```
Output:

```
{
    "thingGroupName": "HalogenBulbs",
    "thingGroupId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "thingGroupArn": "arn:aws:iot:us-west-2:123456789012:thinggroup/HalogenBulbs",
    "version": 1,
    "thingGroupProperties": {},
    "thingGroupMetadata": {
        "parentGroupName": "LightBulbs",
        "rootToParentThingGroups": [
            {
                "groupName": "LightBulbs",
                "groupArn": "arn:aws:iot:us-west-2:123456789012:thinggroup/LightBulbs"
            }
        ],
        "creationDate": 1559927609.897
    }
}
```
For more information, see [Thing Groups](https://docs.aws.amazon.com/iot/latest/developerguide/thing-groups.html) in the *AWS IoT Developers Guide*.
+  For API details, see [DescribeThingGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/describe-thing-group.html) in *AWS CLI Command Reference*.

## describe-thing-type

<a name="iot_DescribeThingType_cli_topic"></a>

The following code example shows how to use describe-thing-type.

AWS CLI
To get information about a thing type
The following describe-thing-type example display information about the specified thing type defined in your AWS account.

```
aws iot describe-thing-type \
    --thing-type-name {{"LightBulb"}}
```
Output:

```
{
    "thingTypeName": "LightBulb",
    "thingTypeId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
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
```
For more information, see [Thing Types](https://docs.aws.amazon.com/iot/latest/developerguide/thing-types.html) in the *AWS IoT Developers Guide*.
+  For API details, see [DescribeThingType](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/describe-thing-type.html) in *AWS CLI Command Reference*.

## describe-thing

<a name="iot_DescribeThing_cli_topic"></a>

The following code example shows how to use describe-thing.

AWS CLI
To display detailed information about a thing
The following describe-thing example display information about a thing (device) that is defined in the AWS IoT registry for your AWS account.
aws iot describe-thing --thing-name "MyLightBulb"
Output:

```
{
    "defaultClientId": "MyLightBulb",
    "thingName": "MyLightBulb",
    "thingId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "thingArn": "arn:aws:iot:us-west-2:123456789012:thing/MyLightBulb",
    "thingTypeName": "LightBulb",
    "attributes": {
        "model": "123",
        "wattage": "75"
    },
    "version": 1
}
```
For more information, see [How to Manage Things with the Registry](https://docs.aws.amazon.com/iot/latest/developerguide/thing-registry.html) in the *AWS IoT Developers Guide*.
+  For API details, see [DescribeThing](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/describe-thing.html) in *AWS CLI Command Reference*.
