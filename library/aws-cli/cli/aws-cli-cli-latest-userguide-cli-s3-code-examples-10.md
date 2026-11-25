---
title: "Amazon S3 examples using AWS CLI: get-bucket-accelerate-configuration"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 examples using AWS CLI: get-bucket-accelerate-configuration."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-9.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-11.md
---

# Amazon S3 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 examples using AWS CLI: get-bucket-accelerate-configuration.

## get-bucket-accelerate-configuration

<a name="s3_GetBucketAccelerateConfiguration_cli_topic"></a>

The following code example shows how to use get-bucket-accelerate-configuration.

AWS CLI
To retrieve the accelerate configuration of a bucket
The following get-bucket-accelerate-configuration example retrieves the accelerate configuration for the specified bucket.

```
aws s3api get-bucket-accelerate-configuration \
    --bucket {{amzn-s3-demo-bucket}}
```
Output:

```
{
    "Status": "Enabled"
}
```
For more information, see [Configuring fast, secure file transfers using Amazon S3 Transfer Acceleration](https://docs.aws.amazon.com/AmazonS3/latest/userguide/transfer-acceleration.html) in the *Amazon S3 User Guide*.
+  For API details, see [GetBucketAccelerateConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/get-bucket-accelerate-configuration.html) in *AWS CLI Command Reference*.

## get-bucket-acl

<a name="s3_GetBucketAcl_cli_topic"></a>

The following code example shows how to use get-bucket-acl.

AWS CLI
To retrieve the access control list of a bucket
The following get-bucket-acl example retrieves the access control list for a bucket named amzn-s3-demo-bucket.

```
aws s3api get-bucket-acl \
    --bucket {{amzn-s3-demo-bucket}}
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
        }
    ]
}
```
For more information, see [Access control list (ACL) overview](https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html) in the *Amazon S3 User Guide*.
+  For API details, see [GetBucketAcl](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/get-bucket-acl.html) in *AWS CLI Command Reference*.

## get-bucket-analytics-configuration

<a name="s3_GetBucketAnalyticsConfiguration_cli_topic"></a>

The following code example shows how to use get-bucket-analytics-configuration.

AWS CLI
To retrieve the analytics configuration for a bucket with a specific ID
The following get-bucket-analytics-configuration example displays the analytics configuration for the specified bucket and ID.

```
aws s3api get-bucket-analytics-configuration \
    --bucket {{amzn-s3-demo-bucket}} \
    --id {{1}}
```
Output:

```
{
    "AnalyticsConfiguration": {
        "StorageClassAnalysis": {},
        "Id": "1"
    }
}
```
For more information, see [Amazon S3 analytics - Storage Class Analysis](https://docs.aws.amazon.com/AmazonS3/latest/userguide/analytics-storage-class.html) in the *Amazon S3 User Guide*.
+  For API details, see [GetBucketAnalyticsConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/get-bucket-analytics-configuration.html) in *AWS CLI Command Reference*.
