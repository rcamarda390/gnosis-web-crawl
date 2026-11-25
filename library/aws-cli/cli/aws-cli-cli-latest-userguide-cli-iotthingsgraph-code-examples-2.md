---
title: "AWS IoT Things Graph examples using AWS CLI: delete-flow-template"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotthingsgraph_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT Things Graph examples using AWS CLI: delete-flow-template."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotthingsgraph-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotthingsgraph-code-examples-3.md
---

# AWS IoT Things Graph examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotthingsgraph_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT Things Graph examples using AWS CLI: delete-flow-template.

## delete-flow-template

<a name="iotthingsgraph_DeleteFlowTemplate_cli_topic"></a>

The following code example shows how to use delete-flow-template.

AWS CLI
To delete a flow
The following delete-flow-template example deletes a flow (workflow).

```
aws iotthingsgraph delete-flow-template \
    --id {{"urn:tdm:us-west-2/123456789012/default:Workflow:MyFlow"}}
```
This command produces no output.
+  For API details, see [DeleteFlowTemplate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotthingsgraph/delete-flow-template.html) in *AWS CLI Command Reference*.

## delete-namespace

<a name="iotthingsgraph_DeleteNamespace_cli_topic"></a>

The following code example shows how to use delete-namespace.

AWS CLI
To delete a namespace
The following delete-namespace example deletes a namespace.

```
aws iotthingsgraph delete-namespace
```
Output:

```
{
    "namespaceArn": "arn:aws:iotthingsgraph:us-west-2:123456789012",
    "namespaceName": "us-west-2/123456789012/default"
}
```
+  For API details, see [DeleteNamespace](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotthingsgraph/delete-namespace.html) in *AWS CLI Command Reference*.

## delete-system-instance

<a name="iotthingsgraph_DeleteSystemInstance_cli_topic"></a>

The following code example shows how to use delete-system-instance.

AWS CLI
To delete a system instance
The following delete-system-instance example deletes a system instance.

```
aws iotthingsgraph delete-system-instance \
    --id {{"urn:tdm:us-west-2/123456789012/default:Deployment:Room218"}}
```
This command produces no output.
+  For API details, see [DeleteSystemInstance](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotthingsgraph/delete-system-instance.html) in *AWS CLI Command Reference*.

## delete-system-template

<a name="iotthingsgraph_DeleteSystemTemplate_cli_topic"></a>

The following code example shows how to use delete-system-template.

AWS CLI
To delete a system
The following delete-system-template example deletes a system.

```
aws iotthingsgraph delete-system-template \
    --id {{"urn:tdm:us-west-2/123456789012/default:System:MySystem"}}
```
This command produces no output.
+  For API details, see [DeleteSystemTemplate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotthingsgraph/delete-system-template.html) in *AWS CLI Command Reference*.

## deploy-system-instance

<a name="iotthingsgraph_DeploySystemInstance_cli_topic"></a>

The following code example shows how to use deploy-system-instance.

AWS CLI
To deploy a system instance
The following deploy-system-instance example deploys a system instance.

```
aws iotthingsgraph deploy-system-instance \
    --id {{"urn:tdm:us-west-2/123456789012/default:Deployment:Room218"}}
```
Output:

```
{
    "summary": {
        "arn": "arn:aws:iotthingsgraph:us-west-2:123456789012:Deployment:Room218",
        "createdAt": 1559249776.254,
        "id": "urn:tdm:us-west-2/123456789012/default:Deployment:Room218",
        "status": "DEPLOYED_IN_TARGET",
        "target": "CLOUD",
        "updatedAt": 1559249776.254
    }
}
```
+  For API details, see [DeploySystemInstance](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotthingsgraph/deploy-system-instance.html) in *AWS CLI Command Reference*.

## deprecate-flow-template

<a name="iotthingsgraph_DeprecateFlowTemplate_cli_topic"></a>

The following code example shows how to use deprecate-flow-template.

AWS CLI
To deprecate a flow
The following deprecate-flow-template example deprecates a flow (workflow).

```
aws iotthingsgraph deprecate-flow-template \
    --id {{"urn:tdm:us-west-2/123456789012/default:Workflow:MyFlow"}}
```
This command produces no output.
+  For API details, see [DeprecateFlowTemplate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotthingsgraph/deprecate-flow-template.html) in *AWS CLI Command Reference*.
