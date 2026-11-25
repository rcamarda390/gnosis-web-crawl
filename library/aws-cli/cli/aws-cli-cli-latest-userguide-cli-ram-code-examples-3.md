---
title: "AWS RAM examples using AWS CLI: create-resource-share (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ram_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS RAM examples using AWS CLI: create-resource-share (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ram-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ram-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ram-code-examples-4.md
---

# AWS RAM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ram_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS RAM examples using AWS CLI: create-resource-share (cont. 1).

## create-resource-share (cont. 1)

```
{
    "resourceShare": {
        "resourceShareArn": "arn:aws:ram:us-west-2:123456789012:resource-share/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "name": "MyNewResourceShare",
        "owningAccountId": "123456789012",
        "allowExternalPrincipals": true,
        "status": "ACTIVE",
        "creationTime": 1634586751.437,
        "lastUpdatedTime": 1634586751.437
    }
}
```
For more information, see [Creating a resource share in AWS RAM](https://docs.aws.amazon.com/ram/latest/userguide/working-with-sharing-create.html) in the *AWS RAM User Guide*.
Example 3: To create a resource share restricted to your AWS Organization
The following create-resource-share example creates a resource share that is restricted to accounts in the AWS Organization that your account is a member of, and adds the specified OU as a principal. All accounts in that OU can use the resources in the resource share.

```
aws ram create-resource-share \
    --name {{MyNewResourceShare}} \
    --no-allow-external-principals \
    --principals {{arn:aws:organizations::123456789012:ou/o-63bEXAMPLE/ou-46xi-rEXAMPLE}}
```
Output:

```
{
    "resourceShare": {
        "resourceShareArn": "arn:aws:ram:us-west-2:123456789012:resource-share/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "name": "MyNewResourceShare",
        "owningAccountId": "123456789012",
        "allowExternalPrincipals": false,
        "status": "ACTIVE",
        "creationTime": 1634587042.49,
        "lastUpdatedTime": 1634587042.49
    }
}
```
For more information, see [Creating a resource share in AWS RAM](https://docs.aws.amazon.com/ram/latest/userguide/working-with-sharing-create.html) in the *AWS RAM User Guide*.
+  For API details, see [CreateResourceShare](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ram/create-resource-share.html) in *AWS CLI Command Reference*.

## delete-resource-share

<a name="ram_DeleteResourceShare_cli_topic"></a>

The following code example shows how to use delete-resource-share.

AWS CLI
To delete a resource share
The following delete-resource-share example deletes the specified resource share.

```
aws ram delete-resource-share \
    --resource-share-arn {{arn:aws:ram:us-west-2:123456789012:resource-share/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "returnValue": true
}
```
For more information, see [Deleting a resource share in AWS RAM](https://docs.aws.amazon.com/ram/latest/userguide/working-with-sharing-delete.html) in the *AWS RAM User Guide*.
+  For API details, see [DeleteResourceShare](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ram/delete-resource-share.html) in *AWS CLI Command Reference*.

## disassociate-resource-share-permission

<a name="ram_DisassociateResourceSharePermission_cli_topic"></a>

The following code example shows how to use disassociate-resource-share-permission.

AWS CLI
To remove a RAM managed permission for a resource type from a resource share
The following disassociate-resource-share-permission example removes the RAM managed permission for Glue databases from the specified resource share.

```
aws ram disassociate-resource-share-permission \
    --resource-share-arn {{arn:aws:ram:us-west-2:123456789012:resource-share/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --permission-arn {{arn:aws:ram::aws:permission/AWSRAMPermissionGlueDatabaseReadWrite}}
```
Output:

```
{
    "returnValue": true
}
```
For more information, see [Managing permissions in AWS RAM](https://docs.aws.amazon.com/ram/latest/userguide/security-ram-permissions.html) in the *AWS RAM User Guide*.
+  For API details, see [DisassociateResourceSharePermission](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ram/disassociate-resource-share-permission.html) in *AWS CLI Command Reference*.
