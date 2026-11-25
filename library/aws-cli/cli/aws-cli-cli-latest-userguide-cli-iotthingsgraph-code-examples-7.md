---
title: "AWS IoT Things Graph examples using AWS CLI: search-entities"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotthingsgraph_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT Things Graph examples using AWS CLI: search-entities."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotthingsgraph-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotthingsgraph-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotthingsgraph-code-examples-8.md
---

# AWS IoT Things Graph examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotthingsgraph_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT Things Graph examples using AWS CLI: search-entities.

## search-entities

<a name="iotthingsgraph_SearchEntities_cli_topic"></a>

The following code example shows how to use search-entities.

AWS CLI
To search for entities
The following search-entities example searches for all entities of type EVENT.

```
aws iotthingsgraph search-entities \
    --entity-types {{"EVENT"}}
```
Output:

```
{
    "descriptions": [
        {
            "id": "urn:tdm:aws/examples:Event:MotionSensorEvent",
            "type": "EVENT",
            "definition": {
                "language": "GRAPHQL",
                "text": "##\n# Description of events emitted by motion sensor.\n##\ntype MotionSensorEvent @eventType(id: \"urn:tdm:aws/examples:event:MotionSensorEvent\",\n            payload: \"urn:tdm:aws/examples:property:MotionSensorStateProperty\") {ignore:void}"
            }
        },
        {
            "id": "urn:tdm:us-west-2/123456789012/default:Event:CameraClickedEventV2",
            "type": "EVENT",
            "definition": {
                "language": "GRAPHQL",
                "text": "type CameraClickedEventV2 @eventType(id: \"urn:tdm:us-west-2/123456789012/default:event:CameraClickedEventV2\",\r\npayload: \"urn:tdm:aws:Property:Boolean\"){ignore:void}"
            }
        },
        {
            "id": "urn:tdm:us-west-2/123456789012/default:Event:MotionSensorEventV2",
            "type": "EVENT",
            "definition": {
                "language": "GRAPHQL",
                "text": "# Event emitted by the motion sensor.\r\ntype MotionSensorEventV2 @eventType(id: \"urn:tdm:us-west-2/123456789012/default:event:MotionSensorEventV2\",\r\npayload: \"urn:tdm:us-west-2/123456789012/default:property:MotionSensorStateProperty2\") {ignore:void}"
            }
        }
    ],
    "nextToken": "urn:tdm:us-west-2/123456789012/default:Event:MotionSensorEventV2"
}
```
+  For API details, see [SearchEntities](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotthingsgraph/search-entities.html) in *AWS CLI Command Reference*.

## search-flow-executions

<a name="iotthingsgraph_SearchFlowExecutions_cli_topic"></a>

The following code example shows how to use search-flow-executions.

AWS CLI
To search for flow executions
The following search-flow-executions example search for all executions of a flow in a specified system instance.

```
aws iotthingsgraph search-flow-executions \
    --system-instance-id {{"urn:tdm:us-west-2/123456789012/default:Deployment:Room218"}}
```
Output:

```
{
    "summaries": [
        {
            "createdAt": 1559247540.656,
            "flowExecutionId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "flowTemplateId": "urn:tdm:us-west-2/123456789012/default:Workflow:MyFlow",
            "status": "RUNNING ",
            "systemInstanceId": "urn:tdm:us-west-2/123456789012/default:System:MySystem",
            "updatedAt": 1559247540.656
        }
    ]
}
```
+  For API details, see [SearchFlowExecutions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotthingsgraph/search-flow-executions.html) in *AWS CLI Command Reference*.

## search-flow-templates

<a name="iotthingsgraph_SearchFlowTemplates_cli_topic"></a>

The following code example shows how to use search-flow-templates.

AWS CLI
To search for flows (or workflows)
The following search-flow-templates example searches for all flows (workflows) that contain the Camera device model.

```
aws iotthingsgraph search-flow-templates \
    --filters name="DEVICE_MODEL_ID",value="urn:tdm:aws/examples:DeviceModel:Camera"
```
Output:

```
{
    "summaries": [
        {
            "id": "urn:tdm:us-west-2/123456789012/default:Workflow:MyFlow",
            "revisionNumber": 1,
            "createdAt": 1559247540.292
        },
        {
            "id": "urn:tdm:us-west-2/123456789012/default:Workflow:SecurityFlow",
            "revisionNumber": 3,
            "createdAt": 1548283099.27
        }
    ]
}
```
+  For API details, see [SearchFlowTemplates](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotthingsgraph/search-flow-templates.html) in *AWS CLI Command Reference*.
