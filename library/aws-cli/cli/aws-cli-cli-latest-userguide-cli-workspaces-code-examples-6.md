---
title: "WorkSpaces examples using AWS CLI: restore-workspace"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_workspaces_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use WorkSpaces examples using AWS CLI: restore-workspace."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workspaces-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workspaces-code-examples-5.md
---

# WorkSpaces examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_workspaces_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use WorkSpaces examples using AWS CLI: restore-workspace.

## restore-workspace

<a name="workspaces_RestoreWorkspace_cli_topic"></a>

The following code example shows how to use restore-workspace.

AWS CLI
To restore a WorkSpace
The following restore-workspace example restores the specified WorkSpace.

```
aws workspaces restore-workspace \
    --workspace-id {{ws-dk1xzr417}}
```
This command produces no output.
For more information, see [Restore a WorkSpace](https://docs.aws.amazon.com/workspaces/latest/adminguide/restore-workspace.html) in the *Amazon WorkSpaces Administration Guide*.
+  For API details, see [RestoreWorkspace](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workspaces/restore-workspace.html) in *AWS CLI Command Reference*.

## start-workspaces

<a name="workspaces_StartWorkspaces_cli_topic"></a>

The following code example shows how to use start-workspaces.

AWS CLI
To start an AutoStop WorkSpace
The following start-workspaces example starts the specified WorkSpace. The WorkSpace must have a running mode of AutoStop.

```
aws workspaces start-workspaces \
    --start-workspace-requests {{WorkspaceId=ws-dk1xzr417}}
```
Output:

```
{
    "FailedRequests": []
}
```
For more information, see [Stop and start an AutoStop WorkSpace](https://docs.aws.amazon.com/workspaces/latest/adminguide/running-mode.html#stop-start-workspace) in the *Amazon WorkSpaces Administration Guide*.
+  For API details, see [StartWorkspaces](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workspaces/start-workspaces.html) in *AWS CLI Command Reference*.

## stop-workspaces

<a name="workspaces_StopWorkspaces_cli_topic"></a>

The following code example shows how to use stop-workspaces.

AWS CLI
To stop an AutoStop WorkSpace
The following stop-workspaces example stops the specified WorkSpace. The WorkSpace must have a running mode of AutoStop.

```
aws workspaces stop-workspaces \
    --stop-workspace-requests {{WorkspaceId=ws-dk1xzr417}}
```
Output:

```
{
    "FailedRequests": []
}
```
For more information, see [Stop and start an AutoStop WorkSpace](https://docs.aws.amazon.com/workspaces/latest/adminguide/running-mode.html#stop-start-workspace) in the *Amazon WorkSpaces Administration Guide*.
+  For API details, see [StopWorkspaces](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workspaces/stop-workspaces.html) in *AWS CLI Command Reference*.

## terminate-workspaces

<a name="workspaces_TerminateWorkspaces_cli_topic"></a>

The following code example shows how to use terminate-workspaces.

AWS CLI
To terminate a WorkSpace
The following terminate-workspaces example terminates the specified workspace.

```
aws workspaces terminate-workspaces \
    --terminate-workspace-requests {{ws-dk1xzr417}}
```
Output:

```
{
    "FailedRequests": []
}
```
For more information, see [Delete a WorkSpace](https://docs.aws.amazon.com/workspaces/latest/adminguide/delete-workspaces.html) in the *Amazon WorkSpaces Administration Guide*.
+  For API details, see [TerminateWorkspaces](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workspaces/terminate-workspaces.html) in *AWS CLI Command Reference*.
