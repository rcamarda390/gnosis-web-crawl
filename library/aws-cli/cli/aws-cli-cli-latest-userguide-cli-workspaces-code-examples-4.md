---
title: "WorkSpaces examples using AWS CLI: describe-workspaces"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_workspaces_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use WorkSpaces examples using AWS CLI: describe-workspaces."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workspaces-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workspaces-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workspaces-code-examples-5.md
---

# WorkSpaces examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_workspaces_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use WorkSpaces examples using AWS CLI: describe-workspaces.

## describe-workspaces

<a name="workspaces_DescribeWorkspaces_cli_topic"></a>

The following code example shows how to use describe-workspaces.

AWS CLI
To describe a WorkSpace
The following describe-workspaces example describes the specified WorkSpace.

```
aws workspaces describe-workspaces \
    --workspace-ids {{ws-dk1xzr417}}
```
Output:

```
{
    "Workspaces": [
        {
            "WorkspaceId": "ws-dk1xzr417",
            "DirectoryId": "d-926722edaf",
            "UserName": "Mary",
            "IpAddress": "172.16.0.175",
            "State": "STOPPED",
            "BundleId": "wsb-0zsvgp8fc",
            "SubnetId": "subnet-500d5819",
            "ComputerName": "WSAMZN-RBSLTTD9",
            "WorkspaceProperties": {
                "RunningMode": "AUTO_STOP",
                "RunningModeAutoStopTimeoutInMinutes": 60,
                "RootVolumeSizeGib": 80,
                "UserVolumeSizeGib": 10,
                "ComputeTypeName": "VALUE"
            },
            "ModificationStates": []
        }
    ]
}
```
For more information, see [Administer your WorkSpaces](https://docs.aws.amazon.com/workspaces/latest/adminguide/administer-workspaces.html) in the *Amazon WorkSpaces Administration Guide*.
+  For API details, see [DescribeWorkspaces](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workspaces/describe-workspaces.html) in *AWS CLI Command Reference*.

## migrate-workspace

<a name="workspaces_MigrateWorkspace_cli_topic"></a>

The following code example shows how to use migrate-workspace.

AWS CLI
To migrate a WorkSpace
The following migrate-workspace example migrates the specified WorkSpace to the specified bundle.

```
aws workspaces migrate-workspace \
    --source-workspace-id {{ws-dk1xzr417}} \
    --bundle-id {{wsb-j4dky1gs4}}
```
Output:

```
{
    "SourceWorkspaceId": "ws-dk1xzr417",
    "TargetWorkspaceId": "ws-x5h1lbkp5"
}
```
For more information, see [Migrate a WorkSpace](https://docs.aws.amazon.com/workspaces/latest/adminguide/migrate-workspaces.html) in the *Amazon WorkSpaces Administration Guide*.
+  For API details, see [MigrateWorkspace](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workspaces/migrate-workspace.html) in *AWS CLI Command Reference*.

## modify-workspace-creation-properties

<a name="workspaces_ModifyWorkspaceCreationProperties_cli_topic"></a>

The following code example shows how to use modify-workspace-creation-properties.

AWS CLI
To modify a WorkSpace creation property of a directory
The following modify-workspace-creation-properties example enables the EnableInternetAccess property for the specified directory. This enables automatic assignment of public IP addresses for the WorkSpaces created for the directory.

```
aws workspaces modify-workspace-creation-properties \
    --resource-id {{d-926722edaf}} \
    --workspace-creation-properties {{EnableInternetAccess=true}}
```
This command produces no output.
For more information, see [Manage directories for WorkSpaces Personal](https://docs.aws.amazon.com/workspaces/latest/adminguide/manage-workspaces-directory.html) in the *Amazon WorkSpaces Administration Guide*.
+  For API details, see [ModifyWorkspaceCreationProperties](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workspaces/modify-workspace-creation-properties.html) in *AWS CLI Command Reference*.
