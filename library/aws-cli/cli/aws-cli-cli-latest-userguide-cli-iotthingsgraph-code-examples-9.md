---
title: "AWS IoT Things Graph examples using AWS CLI: search-things"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotthingsgraph_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT Things Graph examples using AWS CLI: search-things."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotthingsgraph-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotthingsgraph-code-examples-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotthingsgraph-code-examples-10.md
---

# AWS IoT Things Graph examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotthingsgraph_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT Things Graph examples using AWS CLI: search-things.

## search-things

<a name="iotthingsgraph_SearchThings_cli_topic"></a>

The following code example shows how to use search-things.

AWS CLI
To search for things associated with devices and device models
The following search-things example searches for all things that are associated with the HCSR501MotionSensor device.

```
aws iotthingsgraph search-things \
    --entity-id {{"urn:tdm:aws/examples:Device:HCSR501MotionSensor"}}
```
Output:

```
{
    "things": [
        {
            "thingArn": "arn:aws:iot:us-west-2:123456789012:thing/MotionSensor1",
            "thingName": "MotionSensor1"
        },
        {
            "thingArn": "arn:aws:iot:us-west-2:123456789012:thing/TG_MS",
            "thingName": "TG_MS"
        }
    ]
}
```
+  For API details, see [SearchThings](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotthingsgraph/search-things.html) in *AWS CLI Command Reference*.

## tag-resource

<a name="iotthingsgraph_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To create a tag for a resource
The following tag-resource example creates a tag for the specified resource.

```
aws iotthingsgraph tag-resource \
    --resource-arn {{"arn:aws:iotthingsgraph:us-west-2:123456789012:Deployment/default/Room218"}} \
    --tags key="Type",value="Residential"
```
This command produces no output.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotthingsgraph/tag-resource.html) in *AWS CLI Command Reference*.

## undeploy-system-instance

<a name="iotthingsgraph_UndeploySystemInstance_cli_topic"></a>

The following code example shows how to use undeploy-system-instance.

AWS CLI
To undeploy a system instance from its target
The following undeploy-system-instance example removes a system instance from its target.

```
aws iotthingsgraph undeploy-system-instance \
    --id {{"urn:tdm:us-west-2/123456789012/default:Deployment:Room215"}}
```
Output:

```
{
    "summary": {
        "id": "urn:tdm:us-west-2/123456789012/default:Deployment:Room215",
        "arn": "arn:aws:iotthingsgraph:us-west-2:123456789012:Deployment/default/Room215",
        "status": "PENDING_DELETE",
        "target": "GREENGRASS",
        "greengrassGroupName": "ThingsGraphGrnGr",
        "createdAt": 1553189694.255,
        "updatedAt": 1559344549.601,
        "greengrassGroupId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "greengrassGroupVersionId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
    }
}
```
+  For API details, see [UndeploySystemInstance](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotthingsgraph/undeploy-system-instance.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="iotthingsgraph_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove a tag for a resource
The following untag-resource example removes a tag for the specified resource.

```
aws iotthingsgraph untag-resource \
    --resource-arn {{"arn:aws:iotthingsgraph:us-west-2:123456789012:Deployment/default/Room218"}} \
    --tag-keys {{"Type"}}
```
This command produces no output.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotthingsgraph/untag-resource.html) in *AWS CLI Command Reference*.
