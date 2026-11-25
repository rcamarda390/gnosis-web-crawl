---
title: "Systems Manager examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Systems Manager examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-2.md
---

# Systems Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Systems Manager examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Systems Manager.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## add-tags-to-resource

<a name="ssm_AddTagsToResource_cli_topic"></a>

The following code example shows how to use add-tags-to-resource.

AWS CLI
Example 1: To add tags to a maintenance window
The following add-tags-to-resource example adds a tag to the specified maintenance window.

```
aws ssm add-tags-to-resource \
    --resource-type {{"MaintenanceWindow"}} \
    --resource-id {{"mw-03eb9db428EXAMPLE"}} \
    --tags {{"Key=Stack,Value=Production"}}
```
This command produces no output.
Example 2: To add tags to a parameter
The following add-tags-to-resource example adds two tags to the specified parameter.

```
aws ssm add-tags-to-resource \
    --resource-type {{"Parameter"}} \
    --resource-id {{"My-Parameter"}} \
    --tags '{{[{"Key":"Region","Value":"East"},{"Key":"Environment", "Value":"Production"}]}}'
```
This command produces no output.
Example 3: To add tags to an SSM document
The following add-tags-to-resource example adds a tag to the specified document.

```
aws ssm add-tags-to-resource \
    --resource-type {{"Document"}} \
    --resource-id {{"My-Document"}} \
    --tags {{"Key=Quarter,Value=Q322"}}
```
This command produces no output.
For more information, see [Managing tags with Tag Editor](https://docs.aws.amazon.com/tag-editor/latest/userguide/tagging-resources.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [AddTagsToResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/add-tags-to-resource.html) in *AWS CLI Command Reference*.

## associate-ops-item-related-item

<a name="ssm_AssociateOpsItemRelatedItem_cli_topic"></a>

The following code example shows how to use associate-ops-item-related-item.

AWS CLI
To associate a related item
The following associate-ops-item-related-item example associates a related item to the OpsItem.

```
aws ssm associate-ops-item-related-item \
    --ops-item-id {{"oi-649fExample"}} \
    --association-type {{"RelatesTo"}} \
    --resource-type {{"AWS::SSMIncidents::IncidentRecord"}} \
    --resource-uri {{"arn:aws:ssm-incidents::123456789012:incident-record/Example-Response-Plan/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
Output:

```
{
    "AssociationId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
}
```
For more information, see [Creating an incident for an OpsItem](https://docs.aws.amazon.com/systems-manager/latest/userguide/OpsCenter-working-with-OpsItems-create-an-incident.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [AssociateOpsItemRelatedItem](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/associate-ops-item-related-item.html) in *AWS CLI Command Reference*.
