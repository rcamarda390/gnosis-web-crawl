---
title: "AWS RAM examples using AWS CLI: tag-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ram_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS RAM examples using AWS CLI: tag-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ram-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ram-code-examples-10.md
---

# AWS RAM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ram_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS RAM examples using AWS CLI: tag-resource.

## tag-resource

<a name="ram_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To add tags to a resource share
The following tag-resource example adds a tag key project and associated value lima to the specified resource share.

```
aws ram tag-resource \
    --tags {{key=project,value=lima}} \
    --resource-share-arn {{arn:aws:ram:us-west-2:123456789012:resource-share/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output.
For more information, see [Update a resource share in AWS RAM](https://docs.aws.amazon.com/ram/latest/userguide/working-with-sharing-update.html) in the *AWS RAM User Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ram/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="ram_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove tags from a resource share
The following untag-resource example removes the project tag key and associated value from the specified resource share.

```
aws ram untag-resource \
    --tag-keys {{project}} \
    --resource-share-arn {{arn:aws:ram:us-west-2:123456789012:resource-share/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output.
For more information, see [Update a resource share in AWS RAM](https://docs.aws.amazon.com/ram/latest/userguide/working-with-sharing-update.html) in the *AWS RAM User Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ram/untag-resource.html) in *AWS CLI Command Reference*.

## update-resource-share

<a name="ram_UpdateResourceShare_cli_topic"></a>

The following code example shows how to use update-resource-share.

AWS CLI
To update a resource share
The following update-resource-share example changes the specified resource share to allow external principals that are not in an AWS Organization.

```
aws ram update-resource-share \
    --allow-external-principals \
    --resource-share-arn {{arn:aws:ram:us-west-2:123456789012:resource-share/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "resourceShare": {
        "resourceShareArn": "arn:aws:ram:us-west-2:123456789012:resource-share/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "name": "my-resource-share",
        "owningAccountId": "123456789012",
        "allowExternalPrincipals": true,
        "status": "ACTIVE",
        "creationTime": 1565295733.282,
        "lastUpdatedTime": 1565303080.023
    }
}
```
For more information, see [Update a resource share in AWS RAM](https://docs.aws.amazon.com/ram/latest/userguide/working-with-sharing-update.html) in the *AWS RAM User Guide*.
+  For API details, see [UpdateResourceShare](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ram/update-resource-share.html) in *AWS CLI Command Reference*.
