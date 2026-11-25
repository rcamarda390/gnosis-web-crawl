---
title: "AWS IoT Things Graph examples using AWS CLI: update-flow-template"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotthingsgraph_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT Things Graph examples using AWS CLI: update-flow-template."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotthingsgraph-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotthingsgraph-code-examples-9.md
---

# AWS IoT Things Graph examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotthingsgraph_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT Things Graph examples using AWS CLI: update-flow-template.

## update-flow-template

<a name="iotthingsgraph_UpdateFlowTemplate_cli_topic"></a>

The following code example shows how to use update-flow-template.

AWS CLI
To update a flow
The following update-flow-template example updates a flow (workflow). The value of MyFlowDefinition is the GraphQL that models the flow.

```
aws iotthingsgraph update-flow-template \
    --id {{"urn:tdm:us-west-2/123456789012/default:Workflow:MyFlow"}} \
    --definition language=GRAPHQL,text="MyFlowDefinition"
```
Output:

```
{
    "summary": {
        "createdAt": 1559248067.545,
        "id": "urn:tdm:us-west-2/123456789012/default:Workflow:MyFlow",
        "revisionNumber": 2
    }
}
```
+  For API details, see [UpdateFlowTemplate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotthingsgraph/update-flow-template.html) in *AWS CLI Command Reference*.

## update-system-template

<a name="iotthingsgraph_UpdateSystemTemplate_cli_topic"></a>

The following code example shows how to use update-system-template.

AWS CLI
To update a system
The following update-system-template example updates a system. The value of MySystemDefinition is the GraphQL that models the system.

```
aws iotthingsgraph update-system-template \
    --id {{"urn:tdm:us-west-2/123456789012/default:System:MySystem"}} \
    --definition language=GRAPHQL,text="MySystemDefinition"
```
Output:

```
{
    "summary": {
        "createdAt": 1559249776.254,
        "id": "urn:tdm:us-west-2/123456789012/default:System:MySystem",
        "arn": "arn:aws:iotthingsgraph:us-west-2:123456789012:System/default/MySystem",
        "revisionNumber": 2
    }
}
```
+  For API details, see [UpdateSystemTemplate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotthingsgraph/update-system-template.html) in *AWS CLI Command Reference*.

## upload-entity-definitions

<a name="iotthingsgraph_UploadEntityDefinitions_cli_topic"></a>

The following code example shows how to use upload-entity-definitions.

AWS CLI
To upload entity definitions
The following upload-entity-definitions example uploads entity definitions to your namespace. The value of MyEntityDefinitions is the GraphQL that models the entities.

```
aws iotthingsgraph upload-entity-definitions \
    --document language=GRAPHQL,text="MyEntityDefinitions"
```
Output:

```
{
    "uploadId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
+  For API details, see [UploadEntityDefinitions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotthingsgraph/upload-entity-definitions.html) in *AWS CLI Command Reference*.
