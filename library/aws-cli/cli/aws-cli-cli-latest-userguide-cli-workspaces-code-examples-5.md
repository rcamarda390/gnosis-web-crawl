---
title: "WorkSpaces examples using AWS CLI: modify-workspace-properties"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_workspaces_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use WorkSpaces examples using AWS CLI: modify-workspace-properties."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workspaces-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workspaces-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workspaces-code-examples-6.md
---

# WorkSpaces examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_workspaces_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use WorkSpaces examples using AWS CLI: modify-workspace-properties.

## modify-workspace-properties

<a name="workspaces_ModifyWorkspaceProperties_cli_topic"></a>

The following code example shows how to use modify-workspace-properties.

AWS CLI
To modify the running mode of a WorkSpace
The following modify-workspace-properties example sets the running mode of the specified WorkSpace to AUTO_STOP.

```
aws workspaces modify-workspace-properties \
    --workspace-id {{ws-dk1xzr417}} \
    --workspace-properties {{RunningMode=AUTO_STOP}}
```
This command produces no output.
For more information, see [Modify a WorkSpace](https://docs.aws.amazon.com/workspaces/latest/adminguide/modify-workspaces.html) in the *Amazon WorkSpaces Administration Guide*.
+  For API details, see [ModifyWorkspaceProperties](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workspaces/modify-workspace-properties.html) in *AWS CLI Command Reference*.

## modify-workspace-state

<a name="workspaces_ModifyWorkspaceState_cli_topic"></a>

The following code example shows how to use modify-workspace-state.

AWS CLI
To modify the state of a WorkSpace
The following modify-workspace-state example sets the state of the specified WorkSpace to ADMIN_MAINTENANCE.

```
aws workspaces modify-workspace-state \
    --workspace-id {{ws-dk1xzr417}} \
    --workspace-state {{ADMIN_MAINTENANCE}}
```
This command produces no output.
For more information, see [WorkSpace maintenance](https://docs.aws.amazon.com/workspaces/latest/adminguide/workspace-maintenance.html) in the *Amazon WorkSpaces Administration Guide*.
+  For API details, see [ModifyWorkspaceState](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workspaces/modify-workspace-state.html) in *AWS CLI Command Reference*.

## reboot-workspaces

<a name="workspaces_RebootWorkspaces_cli_topic"></a>

The following code example shows how to use reboot-workspaces.

AWS CLI
To reboot a WorkSpace
The following reboot-workspaces example reboots the specified WorkSpace.

```
aws workspaces reboot-workspaces \
    --reboot-workspace-requests {{ws-dk1xzr417}}
```
Output:

```
{
    "FailedRequests": []
}
```
For more information, see [Reboot a WorkSpace](https://docs.aws.amazon.com/workspaces/latest/adminguide/reboot-workspaces.html) in the *Amazon WorkSpaces Administration Guide*.
+  For API details, see [RebootWorkspaces](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workspaces/reboot-workspaces.html) in *AWS CLI Command Reference*.

## rebuild-workspaces

<a name="workspaces_RebuildWorkspaces_cli_topic"></a>

The following code example shows how to use rebuild-workspaces.

AWS CLI
To rebuild a WorkSpace
The following rebuild-workspaces example rebuilds the specified WorkSpace.

```
aws workspaces rebuild-workspaces \
    --rebuild-workspace-requests {{ws-dk1xzr417}}
```
Output:

```
{
    "FailedRequests": []
}
```
For more information, see [Rebuild a WorkSpace](https://docs.aws.amazon.com/workspaces/latest/adminguide/rebuild-workspace.html) in the *Amazon WorkSpaces Administration Guide*.
+  For API details, see [RebuildWorkspaces](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workspaces/rebuild-workspaces.html) in *AWS CLI Command Reference*.

## register-workspace-directory

<a name="workspaces_RegisterWorkspaceDirectory_cli_topic"></a>

The following code example shows how to use register-workspace-directory.

AWS CLI
To register a directory
The following register-workspace-directory example registers the specified directory for use with Amazon WorkSpaces.

```
aws workspaces register-workspace-directory \
    --directory-id {{d-926722edaf}}
```
This command produces no output.
For more information, see [Register an existing AWS Directory Service directory with WorkSpaces Personal](https://docs.aws.amazon.com/workspaces/latest/adminguide/register-deregister-directory.html) in the *Amazon WorkSpaces Administration Guide*.
+  For API details, see [RegisterWorkspaceDirectory](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workspaces/register-workspace-directory.html) in *AWS CLI Command Reference*.
