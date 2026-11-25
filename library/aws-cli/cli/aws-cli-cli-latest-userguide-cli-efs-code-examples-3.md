---
title: "Amazon EFS examples using AWS CLI: describe-tags"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_efs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EFS examples using AWS CLI: describe-tags."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-efs-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-efs-code-examples-2.md
---

# Amazon EFS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_efs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EFS examples using AWS CLI: describe-tags.

## describe-tags

<a name="efs_DescribeTags_cli_topic"></a>

The following code example shows how to use describe-tags.

AWS CLI
To describe the tags for a file system
The following describe-tags example describes the tags for the specified file system.

```
aws efs describe-tags \
    --file-system-id {{fs-c7a0456e}}
```
Output:

```
{
    "Tags": [
        {
            "Key": "Name",
            "Value": "my-file-system"
        },
        {
            "Key": "Department",
            "Value": "Business Intelligence"
        }
    ]
}
```
For more information, see [Managing file system tags](https://docs.aws.amazon.com/efs/latest/ug/manage-fs-tags.html) in the *Amazon Elastic File System User Guide*.
+  For API details, see [DescribeTags](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/efs/describe-tags.html) in *AWS CLI Command Reference*.

## list-tags-for-resource

<a name="efs_ListTagsForResource_cli_topic"></a>

The following code example shows how to use list-tags-for-resource.

AWS CLI
To retrieve the tags for a resource
The following list-tags-for-resource example retrieves the tags associated with the specified file system.

```
aws efs list-tags-for-resource \
    --resource-id {{fs-c7a0456e}}
```
Output:

```
{
    "Tags": [
        {
            "Key": "Name",
            "Value": "my-file-system"
        },
        {
            "Key": "Department",
            "Value": "Business Intelligence"
        }
    ]
}
```
For more information, see [Managing file system tags](https://docs.aws.amazon.com/efs/latest/ug/manage-fs-tags.html) in the *Amazon Elastic File System User Guide*.
+  For API details, see [ListTagsForResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/efs/list-tags-for-resource.html) in *AWS CLI Command Reference*.

## tag-resource

<a name="efs_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To tag a resource
The following tag-resource example adds the tag Department=Business Intelligence to the specified file system.

```
aws efs tag-resource \
    --resource-id {{fs-c7a0456e}} \
    --tags Key=Department,Value="Business Intelligence"
```
This command produces no output.
For more information, see [Managing file system tags](https://docs.aws.amazon.com/efs/latest/ug/manage-fs-tags.html) in the *Amazon Elastic File System User Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/efs/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="efs_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove a tag from a resource
The following untag-resource example removes the tag with the Department tag key from the specified file system.

```
aws efs untag-resource \
    --resource-id {{fs-c7a0456e}} \
    --tag-keys {{Department}}
```
This command produces no output.
For more information, see [Managing file system tags](https://docs.aws.amazon.com/efs/latest/ug/manage-fs-tags.html) in the *Amazon Elastic File System User Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/efs/untag-resource.html) in *AWS CLI Command Reference*.
