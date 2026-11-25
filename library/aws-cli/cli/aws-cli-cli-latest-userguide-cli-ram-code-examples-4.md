---
title: "AWS RAM examples using AWS CLI: disassociate-resource-share"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ram_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS RAM examples using AWS CLI: disassociate-resource-share."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ram-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ram-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ram-code-examples-5.md
---

# AWS RAM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ram_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS RAM examples using AWS CLI: disassociate-resource-share.

## disassociate-resource-share

<a name="ram_DisassociateResourceShare_cli_topic"></a>

The following code example shows how to use disassociate-resource-share.

AWS CLI
To remove a resource from a resource share
The following disassociate-resource-share example removes the specified resource, in this case a VPC subnet, from the specified resource share. Any principals with access to the resource share can no longer perform operations on that resource.

```
aws ram disassociate-resource-share \
    --resource-arns {{arn:aws:ec2:us-west-2:123456789012:subnet/subnet-0250c25a1fEXAMPLE}} \
    --resource-share-arn {{arn:aws:ram:us-west-2:123456789012:resource-share/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "resourceShareAssociations": [
        {
            "resourceShareArn": "arn:aws:ram:us-west-2:123456789012:resource-share/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "associatedEntity": "arn:aws:ec2:us-west-2:123456789012:subnet/subnet-0250c25a1fEXAMPLE",
            "associationType": "RESOURCE",
            "status": "DISASSOCIATING",
            "external": false
        }
    ]
}
```
For more information, see [Update a resource share in AWS RAM](https://docs.aws.amazon.com/ram/latest/userguide/working-with-sharing-update.html) in the *AWS RAM User Guide*.
+  For API details, see [DisassociateResourceShare](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ram/disassociate-resource-share.html) in *AWS CLI Command Reference*.

## enable-sharing-with-aws-organization

<a name="ram_EnableSharingWithAwsOrganization_cli_topic"></a>

The following code example shows how to use enable-sharing-with-aws-organization.

AWS CLI
To enable resource sharing across AWS Organizations
The following enable-sharing-with-aws-organization example enables resource sharing across your organization and organizational units.

```
aws ram enable-sharing-with-aws-organization
```
Output:

```
{
    "returnValue": true
}
```
For more information, see [Sharing your AWS resources](https://docs.aws.amazon.com/ram/latest/userguide/getting-started-sharing.html) in the *AWS RAM User Guide*.
+  For API details, see [EnableSharingWithAwsOrganization](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ram/enable-sharing-with-aws-organization.html) in *AWS CLI Command Reference*.

## get-permission

<a name="ram_GetPermission_cli_topic"></a>

The following code example shows how to use get-permission.

AWS CLI
To retrieve the details for a RAM managed permission
The following get-permission example displays the details for the default version of the specified RAM managed permission.

```
aws ram get-permission \
    --permission-arn {{arn:aws:ram::aws:permission/AWSRAMPermissionGlueTableReadWriteForDatabase}}
```
Output:

```
{
    "permission": {
        "arn": "arn:aws:ram::aws:permission/AWSRAMPermissionGlueTableReadWriteForDatabase",
        "version": "2",
        "defaultVersion": true,
        "name": "AWSRAMPermissionGlueTableReadWriteForDatabase",
        "resourceType": "glue:Database",
        "permission": "{\"Effect\":\"Allow\",\"Action\":[\"glue:GetTable\", \"glue:UpdateTable\", \"glue:DeleteTable\", \"glue:BatchDeleteTable\", \"glue:BatchDeleteTableVersion\", \"glue:GetTableVersion\", \"glue:GetTableVersions\", \"glue:GetPartition\", \"glue:GetPartitions\", \"glue:BatchGetPartition\", \"glue:BatchCreatePartition\", \"glue:CreatePartition\", \"glue:UpdatePartition\", \"glue:BatchDeletePartition\", \"glue:DeletePartition\", \"glue:GetTables\", \"glue:SearchTables\"]}",
        "creationTime": 1624912434.431,
        "lastUpdatedTime": 1624912434.431,
        "isResourceTypeDefault": false
    }
}
```
For more information, see [Viewing managed permissions](https://docs.aws.amazon.com/ram/latest/userguide/working-with-sharing-view-permissions.html) in the *AWS RAM User Guide*.
+  For API details, see [GetPermission](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ram/get-permission.html) in *AWS CLI Command Reference*.
