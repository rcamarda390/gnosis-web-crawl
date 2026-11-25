---
title: "Resource Explorer examples using AWS CLI: delete-index"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_resource-explorer-2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Resource Explorer examples using AWS CLI: delete-index."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-resource-explorer-2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-resource-explorer-2-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-resource-explorer-2-code-examples-4.md
---

# Resource Explorer examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_resource-explorer-2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Resource Explorer examples using AWS CLI: delete-index.

## delete-index

<a name="resource-explorer-2_DeleteIndex_cli_topic"></a>

The following code example shows how to use delete-index.

AWS CLI
To turn off Resource Explorer in an AWS Region by deleting its index
The following delete-index example deletes the specified Resource Explorer index in the AWS Region in which you make the request.

```
aws resource-explorer-2 delete-index \
    --arn {{arn:aws:resource-explorer-2:us-west-2:123456789012:index/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}} \
    --region {{us-west-2}}
```
Output:

```
{
    "Arn": "arn:aws:resource-explorer-2:us-west-2:123456789012:index/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "State": "DELETING"
}
```
For more information about deleting an index, see [Turning off Resource Explorer](https://docs.aws.amazon.com/resource-explorer/latest/userguide/manage-service-turn-off.html) in the *AWS Resource Explorer Users Guide*.
+  For API details, see [DeleteIndex](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/resource-explorer-2/delete-index.html) in *AWS CLI Command Reference*.

## delete-view

<a name="resource-explorer-2_DeleteView_cli_topic"></a>

The following code example shows how to use delete-view.

AWS CLI
To delete a Resource Explorer view
The following delete-view example deletes a view specified by its ARN.

```
aws resource-explorer-2 delete-view \
    --view-arn {{arn:aws:resource-explorer-2:us-west-2:123456789012:view/EC2-Only-View/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "ViewArn": "arn:aws:resource-explorer-2:us-west-2:123456789012:view/EC2-Only-View/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Deleting views in Resource Explorer](https://docs.aws.amazon.com/resource-explorer/latest/userguide/configure-views-delete.html) in the *AWS Resource Explorer Users Guide*.
+  For API details, see [DeleteView](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/resource-explorer-2/delete-view.html) in *AWS CLI Command Reference*.

## disassociate-default-view

<a name="resource-explorer-2_DisassociateDefaultView_cli_topic"></a>

The following code example shows how to use disassociate-default-view.

AWS CLI
To remove the default Resource Explorer view for an AWS Region
The following disassociate-default-view example removes the default Resource Explorer view for the AWS Region in which you call the operation. After performing this operation, all search operations in the Region must explicitly specify a view or the operation fails.

```
aws resource-explorer-2 disassociate-default-view
```
This command produces no output.
For more information, see [Setting a default view in an AWS Region](https://docs.aws.amazon.com/resource-explorer/latest/userguide/configure-views-set-default.html) in the *AWS Resource Explorer Users Guide*.
+  For API details, see [DisassociateDefaultView](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/resource-explorer-2/disassociate-default-view.html) in *AWS CLI Command Reference*.

## get-default-view

<a name="resource-explorer-2_GetDefaultView_cli_topic"></a>

The following code example shows how to use get-default-view.

AWS CLI
To retrieve the Resource Explorer view that is the default view for its AWS Region
The following get-default-view example retrieves the ARN of the view that is the default for the AWS Region in which you call the operation.

```
aws resource-explorer-2 get-default-view
```
Output:

```
{
    "ViewArn": "arn:aws:resource-explorer-2:us-west-2:123456789012:view/default-view/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Setting a default view in an AWS Region](https://docs.aws.amazon.com/resource-explorer/latest/userguide/configure-views-set-default.html) in the *AWS Resource Explorer Users Guide*.
+  For API details, see [GetDefaultView](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/resource-explorer-2/get-default-view.html) in *AWS CLI Command Reference*.
