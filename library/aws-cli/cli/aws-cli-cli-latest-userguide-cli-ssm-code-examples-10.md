---
title: "Systems Manager examples using AWS CLI: delete-patch-baseline"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Systems Manager examples using AWS CLI: delete-patch-baseline."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-9.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-11.md
---

# Systems Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Systems Manager examples using AWS CLI: delete-patch-baseline.

## delete-patch-baseline

<a name="ssm_DeletePatchBaseline_cli_topic"></a>

The following code example shows how to use delete-patch-baseline.

AWS CLI
To delete a patch baseline
The following delete-patch-baseline example deletes the specified patch baseline.

```
aws ssm delete-patch-baseline \
    --baseline-id {{"pb-045f10b4f382baeda"}}
```
Output:

```
{
    "BaselineId": "pb-045f10b4f382baeda"
}
```
For more information, see [Update or Delete a Patch Baseline (Console)](https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-baseline-update-or-delete.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [DeletePatchBaseline](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/delete-patch-baseline.html) in *AWS CLI Command Reference*.

## delete-resource-data-sync

<a name="ssm_DeleteResourceDataSync_cli_topic"></a>

The following code example shows how to use delete-resource-data-sync.

AWS CLI
To delete a resource data sync
The following delete-resource-data-sync example deletes a resource data sync.

```
aws ssm delete-resource-data-sync \
    --sync-name {{"ssm-resource-data-sync"}}
```
This command produces no output.
For more information, see [Creating a resource data sync for Inventory](https://docs.aws.amazon.com/systems-manager/latest/userguide/inventory-create-resource-data-sync.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [DeleteResourceDataSync](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/delete-resource-data-sync.html) in *AWS CLI Command Reference*.

## deregister-managed-instance

<a name="ssm_DeregisterManagedInstance_cli_topic"></a>

The following code example shows how to use deregister-managed-instance.

AWS CLI
To deregister a managed instance
The following deregister-managed-instance example deregisters the specified managed instance.

```
aws ssm deregister-managed-instance \
    --instance-id '{{mi-08ab247cdfEXAMPLE}}'
```
This command produces no output.
For more information, see [Deregistering managed nodes in a hybrid and multicloud environment](https://docs.aws.amazon.com/systems-manager/latest/userguide/fleet-manager-deregister-hybrid-nodes.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [DeregisterManagedInstance](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/deregister-managed-instance.html) in *AWS CLI Command Reference*.

## deregister-patch-baseline-for-patch-group

<a name="ssm_DeregisterPatchBaselineForPatchGroup_cli_topic"></a>

The following code example shows how to use deregister-patch-baseline-for-patch-group.

AWS CLI
To deregister a patch group from a patch baseline
The following deregister-patch-baseline-for-patch-group example deregisters the specified patch group from the specified patch baseline.

```
aws ssm deregister-patch-baseline-for-patch-group \
    --patch-group {{"Production"}} \
    --baseline-id {{"pb-0ca44a362fEXAMPLE"}}
```
Output:

```
{
    "PatchGroup":"Production",
    "BaselineId":"pb-0ca44a362fEXAMPLE"
}
```
For more information, see [Add a Patch Group to a Patch Baseline](https://docs.aws.amazon.com/systems-manager/latest/userguide/sysman-patch-group-patchbaseline.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [DeregisterPatchBaselineForPatchGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/deregister-patch-baseline-for-patch-group.html) in *AWS CLI Command Reference*.
