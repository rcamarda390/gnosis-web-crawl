---
title: "Amazon S3 examples using AWS CLI: get-object-acl"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 examples using AWS CLI: get-object-acl."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-16.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-18.md
---

# Amazon S3 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 examples using AWS CLI: get-object-acl.

## get-object-acl

<a name="s3_GetObjectAcl_cli_topic"></a>

The following code example shows how to use get-object-acl.

AWS CLI
To retrieve the access control list of an object
The following get-object-acl example retrieves the access control list for an object in a bucket named amzn-s3-demo-bucket.

```
aws s3api get-object-acl \
    --bucket {{amzn-s3-demo-bucket}} \
    --key {{index.html}}
```
Output:

```
{
    "Owner": {
        "DisplayName": "my-username",
        "ID": "7009a8971cd538e11f6b6606438875e7c86c5b672f46db45460ddcd087d36c32"
    },
    "Grants": [
        {
            "Grantee": {
                "DisplayName": "my-username",
                "ID": "7009a8971cd538e11f6b6606438875e7c86c5b672f46db45460ddcd087d36c32"
            },
            "Permission": "FULL_CONTROL"
        },
        {
            "Grantee": {
                "URI": "http://acs.amazonaws.com/groups/global/AllUsers"
            },
            "Permission": "READ"
        }
    ]
}
```
For more information, see [Access control list (ACL) overview](https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html) in the *Amazon S3 User Guide*.
+  For API details, see [GetObjectAcl](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/get-object-acl.html) in *AWS CLI Command Reference*.

## get-object-attributes

<a name="s3_GetObjectAttributes_cli_topic"></a>

The following code example shows how to use get-object-attributes.

AWS CLI
To retrieves metadata from an object without returning the object itself
The following get-object-attributes example retrieves metadata from the object doc1.rtf.

```
aws s3api get-object-attributes \
    --bucket {{amzn-s3-demo-bucket}} \
    --key {{doc1.rtf}} \
    --object-attributes {{"StorageClass"}} {{"ETag"}} {{"ObjectSize"}}
```
Output:

```
{
    "LastModified": "2022-03-15T19:37:31+00:00",
    "VersionId": "IuCPjXTDzHNfldAuitVBIKJpF2p1fg4P",
    "ETag": "b662d79adeb7c8d787ea7eafb9ef6207",
    "StorageClass": "STANDARD",
    "ObjectSize": 405
}
```
For more information, see [Working with object metadata](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingMetadata.html) in the *Amazon S3 User Guide*.
+  For API details, see [GetObjectAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/get-object-attributes.html) in *AWS CLI Command Reference*.

## get-object-legal-hold

<a name="s3_GetObjectLegalHold_cli_topic"></a>

The following code example shows how to use get-object-legal-hold.

AWS CLI
To retrieve the Legal Hold status of an object
The following get-object-legal-hold example retrieves the Legal Hold status for the specified object.

```
aws s3api get-object-legal-hold \
    --bucket {{amzn-s3-demo-bucket}} \
    --key {{doc1.rtf}}
```
Output:

```
{
    "LegalHold": {
        "Status": "ON"
    }
}
```
For more information, see [Locking objects with Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html) in the *Amazon S3 User Guide*.
+  For API details, see [GetObjectLegalHold](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/get-object-legal-hold.html) in *AWS CLI Command Reference*.
