---
title: "Resource Explorer examples using AWS CLI: search (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_resource-explorer-2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Resource Explorer examples using AWS CLI: search (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-resource-explorer-2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-resource-explorer-2-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-resource-explorer-2-code-examples-9.md
---

# Resource Explorer examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_resource-explorer-2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Resource Explorer examples using AWS CLI: search (cont. 2).

## search (cont. 2)

For more information, see [Using AWS Resource Explorer to search for resources](https://docs.aws.amazon.com/resource-explorer/latest/userguide/using-search.html) in the *AWS Resource Explorer Users Guide*.
+  For API details, see [Search](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/resource-explorer-2/search.html) in *AWS CLI Command Reference*.

## tag-resource

<a name="resource-explorer-2_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To tag a Resource Explorer view
The following tag-resource example adds the tag key "environment" with the value "production" to the view with the specified ARN.

```
aws resource-explorer-2 tag-resource \
    --resource-arn {{arn:aws:resource-explorer-2:us-west-2:123456789012:view/My-View//a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --tags {{environment=production}}
```
This command produces no output.
For more information, see [Adding tags to views](https://docs.aws.amazon.com/resource-explorer/latest/userguide/configure-views-tag.html) in the *AWS Resource Explorer Users Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/resource-explorer-2/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="resource-explorer-2_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove a tag from a Resource Explorer view
The following untag-resource example removes any tag with the key name "environment" from the view with the specified ARN.

```
aws resource-explorer-2 untag-resource \
    --resource-arn {{arn:aws:resource-explorer-2:us-west-2:123456789012:view/My-View//a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --tag-keys {{environment}}
```
This command produces no output.
For more information, see [Adding tags to views](https://docs.aws.amazon.com/resource-explorer/latest/userguide/configure-views-tag.html) in the *AWS Resource Explorer Users Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/resource-explorer-2/untag-resource.html) in *AWS CLI Command Reference*.

## update-index-type

<a name="resource-explorer-2_UpdateIndexType_cli_topic"></a>

The following code example shows how to use update-index-type.

AWS CLI
To change the type of a Resource Explorer index
The following update-index-type example converts the specified index from type local to type aggregator to turn on the ability to search for resources across all AWS Regions in the account. You must send the request to the AWS Region that contains the index you want to update.

```
aws resource-explorer-2 update-index-type \
    --arn {{arn:aws:resource-explorer-2:us-west-2:123456789012:index/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --type {{aggregator}} \
    --region {{us-west-2}}
```
Output:

```
{
    "Arn":"arn:aws:resource-explorer-2:us-west-2:123456789012:index/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "LastUpdatedAt":"2022-07-13T18:41:58.799Z",
    "State":"updating",
    "Type":"aggregator"
}
```
For more information about changing an index's type, see [Turning on cross-Region search by creating an aggregator index](https://docs.aws.amazon.com/resource-explorer/latest/userguide/manage-aggregator-region.html) in the *AWS Resource Explorer Users Guide*.
+  For API details, see [UpdateIndexType](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/resource-explorer-2/update-index-type.html) in *AWS CLI Command Reference*.
