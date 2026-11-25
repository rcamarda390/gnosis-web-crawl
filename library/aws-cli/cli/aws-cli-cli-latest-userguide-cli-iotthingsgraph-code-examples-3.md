---
title: "AWS IoT Things Graph examples using AWS CLI: deprecate-system-template"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotthingsgraph_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT Things Graph examples using AWS CLI: deprecate-system-template."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotthingsgraph-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotthingsgraph-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotthingsgraph-code-examples-4.md
---

# AWS IoT Things Graph examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotthingsgraph_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT Things Graph examples using AWS CLI: deprecate-system-template.

## deprecate-system-template

<a name="iotthingsgraph_DeprecateSystemTemplate_cli_topic"></a>

The following code example shows how to use deprecate-system-template.

AWS CLI
To deprecate a system
The following deprecate-system-template example deprecates a system.

```
aws iotthingsgraph deprecate-system-template \
    --id {{"urn:tdm:us-west-2/123456789012/default:System:MySystem"}}
```
This command produces no output.
+  For API details, see [DeprecateSystemTemplate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotthingsgraph/deprecate-system-template.html) in *AWS CLI Command Reference*.

## describe-namespace

<a name="iotthingsgraph_DescribeNamespace_cli_topic"></a>

The following code example shows how to use describe-namespace.

AWS CLI
To get a description of your namespace
The following describe-namespace example gets a description of your namespace.

```
aws iotthingsgraph describe-namespace
```
Output:

```
{
    "namespaceName": "us-west-2/123456789012/default",
    "trackingNamespaceName": "aws",
    "trackingNamespaceVersion": 1,
    "namespaceVersion": 5
}
```
+  For API details, see [DescribeNamespace](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotthingsgraph/describe-namespace.html) in *AWS CLI Command Reference*.

## dissociate-entity-from-thing

<a name="iotthingsgraph_DissociateEntityFromThing_cli_topic"></a>

The following code example shows how to use dissociate-entity-from-thing.

AWS CLI
To dissociate a thing from a device
The following dissociate-entity-from-thing example dissociates a thing from a device.

```
aws iotthingsgraph dissociate-entity-from-thing \
    --thing-name {{"MotionSensorName"}} \
    --entity-type {{"DEVICE"}}
```
This command produces no output.
+  For API details, see [DissociateEntityFromThing](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotthingsgraph/dissociate-entity-from-thing.html) in *AWS CLI Command Reference*.

## get-entities

<a name="iotthingsgraph_GetEntities_cli_topic"></a>

The following code example shows how to use get-entities.

AWS CLI
To get definitions for entities
The following get-entities example gets a definition for a device model.

```
aws iotthingsgraph get-entities \
    --ids {{"urn:tdm:aws/examples:DeviceModel:MotionSensor"}}
```
Output:

```
{
    "descriptions": [
        {
            "id": "urn:tdm:aws/examples:DeviceModel:MotionSensor",
            "type": "DEVICE_MODEL",
            "createdAt": 1559256190.599,
            "definition": {
                "language": "GRAPHQL",
                "text": "##\n# Specification of motion sensor devices interface.\n##\ntype MotionSensor @deviceModel(id: \"urn:tdm:aws/examples:deviceModel:MotionSensor\",\n        capability: \"urn:tdm:aws/examples:capability:MotionSensorCapability\") {ignore:void}"
            }
        }
    ]
}
```
+  For API details, see [GetEntities](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotthingsgraph/get-entities.html) in *AWS CLI Command Reference*.

## get-flow-template-revisions

<a name="iotthingsgraph_GetFlowTemplateRevisions_cli_topic"></a>

The following code example shows how to use get-flow-template-revisions.

AWS CLI
To get revision information about a flow
The following get-flow-template-revisions example gets revision information about a flow (workflow).

```
aws iotthingsgraph get-flow-template-revisions \
    --id {{urn:tdm:us-west-2/123456789012/default:Workflow:MyFlow}}
```
Output:

```
{
    "summaries": [
        {
            "id": "urn:tdm:us-west-2/123456789012/default:Workflow:MyFlow",
            "revisionNumber": 1,
            "createdAt": 1559247540.292
        }
    ]
}
```
+  For API details, see [GetFlowTemplateRevisions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotthingsgraph/get-flow-template-revisions.html) in *AWS CLI Command Reference*.
