---
title: "WorkSpaces examples using AWS CLI: delete-tags"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_workspaces_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use WorkSpaces examples using AWS CLI: delete-tags."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workspaces-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workspaces-code-examples-3.md
---

# WorkSpaces examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_workspaces_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use WorkSpaces examples using AWS CLI: delete-tags.

## delete-tags

<a name="workspaces_DeleteTags_cli_topic"></a>

The following code example shows how to use delete-tags.

AWS CLI
To delete a tag from a WorkSpace
The following delete-tags example deletes the specified tag from the specified WorkSpace.

```
aws workspaces delete-tags \
    --resource-id {{ws-dk1xzr417}} \
    --tag-keys {{Department}}
```
This command produces no output.
For more information, see [Tag WorkSpaces resources](https://docs.aws.amazon.com/workspaces/latest/adminguide/tag-workspaces-resources.html) in the *Amazon WorkSpaces Administration Guide*.
+  For API details, see [DeleteTags](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workspaces/delete-tags.html) in *AWS CLI Command Reference*.

## deregister-workspace-directory

<a name="workspaces_DeregisterWorkspaceDirectory_cli_topic"></a>

The following code example shows how to use deregister-workspace-directory.

AWS CLI
To deregister a directory
The following deregister-workspace-directory example deregisters the specified directory.

```
aws workspaces deregister-workspace-directory \
    --directory-id {{d-926722edaf}}
```
This command produces no output.
For more information, see [Register a directory with WorkSpaces](https://docs.aws.amazon.com/workspaces/latest/adminguide/register-deregister-directory.html) in the *Amazon WorkSpaces Administration Guide*.
+  For API details, see [DeregisterWorkspaceDirectory](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workspaces/deregister-workspace-directory.html) in *AWS CLI Command Reference*.

## describe-tags

<a name="workspaces_DescribeTags_cli_topic"></a>

The following code example shows how to use describe-tags.

AWS CLI
To describe the tags for a WorkSpace
The following describe-tags example describes the tags for the specified WorkSpace.

```
aws workspaces describe-tags \
    --resource-id {{ws-dk1xzr417}}
```
Output:

```
{
    "TagList": [
        {
            "Key": "Department",
            "Value": "Finance"
        }
    ]
}
```
For more information, see [Tag WorkSpaces resources](https://docs.aws.amazon.com/workspaces/latest/adminguide/tag-workspaces-resources.html) in the *Amazon WorkSpaces Administration Guide*.
+  For API details, see [DescribeTags](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workspaces/describe-tags.html) in *AWS CLI Command Reference*.

## describe-workspace-bundles

<a name="workspaces_DescribeWorkspaceBundles_cli_topic"></a>

The following code example shows how to use describe-workspace-bundles.

AWS CLI
To list the bundles provided by Amazon
The following describe-workspace-bundles example lists the names and IDs of the bundles provided by Amazon, in table format and sorted by name.

```
aws workspaces describe-workspace-bundles \
    --owner {{AMAZON}} \
    --query {{"Bundles[*].[Name, BundleId]"}}
```
Output:

```
[
    [
        "Standard with Amazon Linux 2",
        "wsb-clj85qzj1"
    ],
    [
        "Performance with Windows 10 (Server 2016 based)",
        "wsb-gm4d5tx2v"
    ],
    [
        "PowerPro with Windows 7",
        "wsb-1pzkp0bx4"
    ],
    [
        "Power with Amazon Linux 2",
        "wsb-2bs6k5lgn"
    ],
    [
        "Graphics with Windows 10 (Server 2019 based)",
        "wsb-03gyjnfyy"
    ]
]
```
For more information, see [WorkSpaces bundles and images](https://docs.aws.amazon.com/workspaces/latest/adminguide/amazon-workspaces-bundles.html) in the *Amazon WorkSpaces Administration Guide*.
+  For API details, see [DescribeWorkspaceBundles](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workspaces/describe-workspace-bundles.html) in *AWS CLI Command Reference*.

## describe-workspace-directories

<a name="workspaces_DescribeWorkspaceDirectories_cli_topic"></a>

The following code example shows how to use describe-workspace-directories.

AWS CLI
To describe a registered directory
The following describe-workspace-directories example describes the specified registered directory.

```
aws workspaces describe-workspace-directories \
    --directory-ids {{d-926722edaf}}
```
Output:
