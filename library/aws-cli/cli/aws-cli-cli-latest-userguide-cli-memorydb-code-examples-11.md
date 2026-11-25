---
title: "MemoryDB examples using AWS CLI: list-tags"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_memorydb_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use MemoryDB examples using AWS CLI: list-tags."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-memorydb-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-memorydb-code-examples-10.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-memorydb-code-examples-12.md
---

# MemoryDB examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_memorydb_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MemoryDB examples using AWS CLI: list-tags.

## list-tags

<a name="memorydb_ListTags_cli_topic"></a>

The following code example shows how to use list-tags.

AWS CLI
To return a list of tags
The following list-tags example returns a list of tags.

```
aws memorydb list-tags \
    --resource-arn {{arn:aws:memorydb:us-west-2:491658xxxxxx:cluster/my-cluster}}
```
Output:

```
{
    "TagList": [
        {
            "Key": "mytag",
            "Value": "myvalue"
        }
    ]
}
```
For more information, see [Tagging resources](https://docs.aws.amazon.com/memorydb/latest/devguide/tagging-resources.html) in the *MemoryDB User Guide*.
+  For API details, see [ListTags](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/memorydb/list-tags.html) in *AWS CLI Command Reference*.

## reset-parameter-group

<a name="memorydb_ResetParameterGroup_cli_topic"></a>

The following code example shows how to use reset-parameter-group.

AWS CLI
To reset a parameter group
The following reset-parameter-group example resets a parameter group.

```
aws memorydb reset-parameter-group \
    --parameter-group-name {{my-parameter-group}} \
    --all-parameters
```
Output:

```
{
    "ParameterGroup": {
        "Name": "my-parameter-group",
        "Family": "memorydb_redis6",
        "Description": "my parameter group",
        "ARN": "arn:aws:memorydb:us-west-2:491658xxxxxx:parametergroup/my-parameter-group"
    }
}
```
For more information, see [Configuring engine parameters using parameter groups](https://docs.aws.amazon.com/memorydb/latest/devguide/parametergroups.html) in the *MemoryDB User Guide*.
+  For API details, see [ResetParameterGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/memorydb/reset-parameter-group.html) in *AWS CLI Command Reference*.

## tag-resource

<a name="memorydb_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To tag a resource
The following tag-resource example adds a tag to a resource.

```
aws memorydb tag-resource \
    --resource-arn {{arn:aws:memorydb:us-west-2:491658xxxxxx:cluster/my-cluster}} \
    --tags Key="mykey",Value="myvalue"
```
Output:

```
{
    "TagList": [
        {
            "Key": "mytag",
            "Value": "myvalue"
        },
        {
            "Key": "mykey",
            "Value": "myvalue"
        }
    ]
}
```
For more information, see [Tagging resources](https://docs.aws.amazon.com/memorydb/latest/devguide/tagging-resources.html) in the *MemoryDB User Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/memorydb/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="memorydb_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove a tag from a resource
The following untag-resource example removes a tag from a resource.

```
aws memorydb untag-resource \
    --resource-arn {{arn:aws:memorydb:us-west-2:491658xxxxx:cluster/my-cluster}} \
    --tag-keys {{mykey}}
```
Output:

```
{
    "TagList": [
        {
            "Key": "mytag",
            "Value": "myvalue"
        }
    ]
}
```
For more information, see [Tagging resources](https://docs.aws.amazon.com/memorydb/latest/devguide/tagging-resources.html) in the *MemoryDB User Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/memorydb/untag-resource.html) in *AWS CLI Command Reference*.
