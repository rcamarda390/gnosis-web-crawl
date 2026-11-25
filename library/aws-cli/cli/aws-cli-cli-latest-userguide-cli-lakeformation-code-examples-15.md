---
title: "Lake Formation examples using AWS CLI: register-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_lakeformation_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Lake Formation examples using AWS CLI: register-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lakeformation-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lakeformation-code-examples-14.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lakeformation-code-examples-16.md
---

# Lake Formation examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_lakeformation_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Lake Formation examples using AWS CLI: register-resource.

## register-resource

<a name="lakeformation_RegisterResource_cli_topic"></a>

The following code example shows how to use register-resource.

AWS CLI
Example 1: To register data lake storage using Service Linked Role
The following register-resource example registers the resource as managed by the Lake Formation using Service linked role.

```
aws lakeformation register-resource \
    --cli-input-json {{file://input.json}}
```
Contents of input.json:

```
{
    "ResourceArn": "arn:aws:s3:::amzn-s3-demo-bucket",
    "UseServiceLinkedRole": true
}
```
This command produces no output.
For more information, see [Adding an Amazon S3 location to your data lake](https://docs.aws.amazon.com/lake-formation/latest/dg/register-data-lake.html) in the *AWS Lake Formation Developer Guide*.
Example 2: To register data lake storage using custom role
The following register-resource example registers the resource as managed by the Lake Formation using custom role.

```
aws lakeformation register-resource \
    --cli-input-json {{file://input.json}}
```
Contents of input.json:

```
{
    "ResourceArn": "arn:aws:s3:::amzn-s3-demo-bucket",
    "UseServiceLinkedRole": false,
    "RoleArn": "arn:aws:iam::123456789111:role/LF-GlueServiceRole"
}
```
This command produces no output.
For more information, see [Adding an Amazon S3 location to your data lake](https://docs.aws.amazon.com/lake-formation/latest/dg/register-data-lake.html) in the *AWS Lake Formation Developer Guide*.
+  For API details, see [RegisterResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lakeformation/register-resource.html) in *AWS CLI Command Reference*.

## remove-lf-tags-from-resource

<a name="lakeformation_RemoveLfTagsFromResource_cli_topic"></a>

The following code example shows how to use remove-lf-tags-from-resource.

AWS CLI
To remove LF-Tag from a resource
The following remove-lf-tags-from-resource example removes the LF-Tag association with the table resource.

```
aws lakeformation remove-lf-tags-from-resource \
    --cli-input-json {{file://input.json}}
```
Contents of input.json:

```
{
    "CatalogId": "123456789111",
    "Resource": {
        "Table": {
            "CatalogId": "123456789111",
            "DatabaseName": "tpc",
            "Name": "dl_tpc_promotion"
        }
    },
    "LFTags": [{
        "CatalogId": "123456789111",
        "TagKey": "usergroup",
        "TagValues": [
            "developer"
        ]
    }]
}
```
Output:

```
{
    "Failures": []
}
```
For more information, see [Assigning LF-Tags to Data Catalog resources](https://docs.aws.amazon.com/lake-formation/latest/dg/TBAC-assigning-tags.html) in the *AWS Lake Formation Developer Guide*.
+  For API details, see [RemoveLfTagsFromResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lakeformation/remove-lf-tags-from-resource.html) in *AWS CLI Command Reference*.

## revoke-permissions

<a name="lakeformation_RevokePermissions_cli_topic"></a>

The following code example shows how to use revoke-permissions.

AWS CLI
To revoke permissions on resources from the principal
The following revoke-permissions example revoke principal access to specific table of a given database.

```
aws lakeformation revoke-permissions \
    --cli-input-json {{file://input.json}}
```
Contents of input.json:

```
{
    "CatalogId": "123456789111",
    "Principal": {
        "DataLakePrincipalIdentifier": "arn:aws:iam::123456789111:user/lf-developer"
    },
    "Resource": {
        "Table": {
            "CatalogId": "123456789111",
            "DatabaseName": "tpc",
            "Name": "dl_tpc_promotion"
        }
    },
    "Permissions": [
        "ALL"
    ],
    "PermissionsWithGrantOption": []
}
```
This command produces no output.
For more information, see [Granting and revoking permissions on Data Catalog resources](https://docs.aws.amazon.com/lake-formation/latest/dg/granting-catalog-permissions.html) in the *AWS Lake Formation Developer Guide*.
+  For API details, see [RevokePermissions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lakeformation/revoke-permissions.html) in *AWS CLI Command Reference*.
