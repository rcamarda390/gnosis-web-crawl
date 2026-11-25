---
title: "Amazon S3 examples using AWS CLI: put-bucket-acl"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 examples using AWS CLI: put-bucket-acl."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-28.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-30.md
---

# Amazon S3 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 examples using AWS CLI: put-bucket-acl.

## put-bucket-acl

<a name="s3_PutBucketAcl_cli_topic"></a>

The following code example shows how to use put-bucket-acl.

AWS CLI
To set the access control list for a bucket
The following put-bucket-acl example grants full control to two AWS users (*user1@example.com* and *user2@example.com*) and read permission to everyone.

```
aws s3api put-bucket-acl \
    --bucket {{amzn-s3-demo-bucket}} \
    --grant-full-control {{emailaddress=user1@example.com,emailaddress=user2@example.com}} \
    --grant-read {{uri=http://acs.amazonaws.com/groups/global/AllUsers}}
```
This command produces no output.
For more information, see [Configuring ACLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/managing-acls.html) in the *Amazon S3 User Guide*.
+  For API details, see [PutBucketAcl](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/put-bucket-acl.html) in *AWS CLI Command Reference*.

## put-bucket-analytics-configuration

<a name="s3_PutBucketAnalyticsConfiguration_cli_topic"></a>

The following code example shows how to use put-bucket-analytics-configuration.

AWS CLI
To sets an analytics configuration for the bucket
The following put-bucket-analytics-configuration example configures analytics for the specified bucket.

```
aws s3api put-bucket-analytics-configuration \
    --bucket {{amzn-s3-demo-bucket}} \
    --id {{1}} \
    --analytics-configuration '{{{"Id": "1","StorageClassAnalysis": {}}}}'
```
This command produces no output.
For more information, see [Amazon S3 analytics - Storage Class Analysis](https://docs.aws.amazon.com/AmazonS3/latest/userguide/analytics-storage-class.html) in the *Amazon S3 User Guide*.
+  For API details, see [PutBucketAnalyticsConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/put-bucket-analytics-configuration.html) in *AWS CLI Command Reference*.

## put-bucket-cors

<a name="s3_PutBucketCors_cli_topic"></a>

The following code example shows how to use put-bucket-cors.

AWS CLI
To configure CORS for a bucket
The following put-bucket-cors example enables PUT, POST, and DELETE requests from *www.example.com*, and enables GET requests from any domain.

```
aws s3api put-bucket-cors \
    --bucket {{amzn-s3-demo-bucket}} \
    --cors-configuration {{file://cors.json}}
```
Contents of cors.json:

```
{
    "CORSRules": [
        {
            "AllowedOrigins": [
                "http://www.example.com"
            ],
            "AllowedHeaders": [
                "*"
            ],
            "AllowedMethods": [
                "PUT",
                "POST",
                "DELETE"
            ],
            "MaxAgeSeconds": 3000,
            "ExposeHeaders": [
                "x-amz-server-side-encryption"
            ]
        },
        {
            "AllowedOrigins": [
                "*"
            ],
            "AllowedHeaders": [
                "Authorization"
            ],
            "AllowedMethods": [
                "GET"
            ],
            "MaxAgeSeconds": 3000
        }
    ]
}
```
This command produces no output.
For more information, see [Using cross-origin resource sharing (CORS)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/cors.html) in the *Amazon S3 User Guide*.
+  For API details, see [PutBucketCors](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/put-bucket-cors.html) in *AWS CLI Command Reference*.
