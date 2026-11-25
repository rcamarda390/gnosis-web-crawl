---
title: "AWS IoT Things Graph examples using AWS CLI: get-system-template"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotthingsgraph_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT Things Graph examples using AWS CLI: get-system-template."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotthingsgraph-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotthingsgraph-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotthingsgraph-code-examples-7.md
---

# AWS IoT Things Graph examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotthingsgraph_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT Things Graph examples using AWS CLI: get-system-template.

## get-system-template

<a name="iotthingsgraph_GetSystemTemplate_cli_topic"></a>

The following code example shows how to use get-system-template.

AWS CLI
To get a system
The following get-system-template example gets a definition for a system.

```
aws iotthingsgraph get-system-template \
    --id {{"urn:tdm:us-west-2/123456789012/default:System:MySystem"}}
```
Output:

```
{
    "description": {
        "summary": {
            "id": "urn:tdm:us-west-2/123456789012/default:System:MySystem",
            "arn": "arn:aws:iotthingsgraph:us-west-2:123456789012:System/default/MyFlow",
            "revisionNumber": 1,
            "createdAt": 1559247540.656
        },
        "definition": {
            "language": "GRAPHQL",
            "text": "{\ntype MySystem @systemType(id: \"urn:tdm:us-west-2/123456789012/default:System:MySystem\", description: \"\") {\n  camera: Camera @thing(id: \"urn:tdm:aws/examples:deviceModel:Camera\")\n  screen: Screen @thing(id: \"urn:tdm:aws/examples:deviceModel:Screen\")\n  motionSensor: MotionSensor @thing(id: \"urn:tdm:aws/examples:deviceModel:MotionSensor\")\n  MyFlow: MyFlow @workflow(id: \"urn:tdm:us-west-2/123456789012/default:Workflow:MyFlow\")\n}\n}"
        },
        "validatedNamespaceVersion": 5
    }
}
```
+  For API details, see [GetSystemTemplate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotthingsgraph/get-system-template.html) in *AWS CLI Command Reference*.

## get-upload-status

<a name="iotthingsgraph_GetUploadStatus_cli_topic"></a>

The following code example shows how to use get-upload-status.

AWS CLI
To get the status of your entity upload
The following get-upload-status example gets the status of your entity upload operation. The value of MyUploadId is the ID value returned by the upload-entity-definitions operation.

```
aws iotthingsgraph get-upload-status \
    --upload-id {{"MyUploadId"}}
```
Output:

```
{
    "namespaceName": "us-west-2/123456789012/default",
    "namespaceVersion": 5,
    "uploadId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "uploadStatus": "SUCCEEDED"
}
```
+  For API details, see [GetUploadStatus](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotthingsgraph/get-upload-status.html) in *AWS CLI Command Reference*.

## list-flow-execution-messages

<a name="iotthingsgraph_ListFlowExecutionMessages_cli_topic"></a>

The following code example shows how to use list-flow-execution-messages.

AWS CLI
To get information about events in a flow execution
The following list-flow-execution-messages example gets information about events in a flow execution.

```
aws iotthingsgraph list-flow-execution-messages \
    --flow-execution-id {{"urn:tdm:us-west-2/123456789012/default:Workflow:SecurityFlow_2019-05-11T19:39:55.317Z_MotionSensor_69b151ad-a611-42f5-ac21-fe537f9868ad"}}
```
Output:

```
{
    "messages": [
        {
            "eventType": "EXECUTION_STARTED",
            "messageId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "payload": "Flow execution started",
            "timestamp": 1559247540.656
        }
    ]
}
```
+  For API details, see [ListFlowExecutionMessages](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotthingsgraph/list-flow-execution-messages.html) in *AWS CLI Command Reference*.

## list-tags-for-resource

<a name="iotthingsgraph_ListTagsForResource_cli_topic"></a>

The following code example shows how to use list-tags-for-resource.

AWS CLI
To list all tags for a resource
The following list-tags-for-resource example list all tags for an AWS IoT Things Graph resource.

```
aws iotthingsgraph list-tags-for-resource \
    --resource-arn {{"arn:aws:iotthingsgraph:us-west-2:123456789012:Deployment/default/Room218"}}
```
Output:

```
{
    "tags": [
        {
            "key": "Type",
            "value": "Residential"
        }
    ]
}
```
+  For API details, see [ListTagsForResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotthingsgraph/list-tags-for-resource.html) in *AWS CLI Command Reference*.
