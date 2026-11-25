---
title: "Amazon S3 examples using AWS CLI: get-bucket-cors"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 examples using AWS CLI: get-bucket-cors."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-10.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-12.md
---

# Amazon S3 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 examples using AWS CLI: get-bucket-cors.

## get-bucket-cors

<a name="s3_GetBucketCors_cli_topic"></a>

The following code example shows how to use get-bucket-cors.

AWS CLI
To retrieve the CORS configuration of a bucket
The following get-bucket-cors example retrieves the Cross-Origin Resource Sharing configuration for a bucket named amzn-s3-demo-bucket.

```
aws s3api get-bucket-cors \
    --bucket {{amzn-s3-demo-bucket}}
```
Output:

```
{
    "CORSRules": [
        {
            "AllowedHeaders": [
                "*"
            ],
            "ExposeHeaders": [
                "x-amz-server-side-encryption"
            ],
            "AllowedMethods": [
                "PUT",
                "POST",
                "DELETE"
            ],
            "MaxAgeSeconds": 3000,
            "AllowedOrigins": [
                "http://www.example.com"
            ]
        },
        {
            "AllowedHeaders": [
                "Authorization"
            ],
            "MaxAgeSeconds": 3000,
            "AllowedMethods": [
                "GET"
            ],
            "AllowedOrigins": [
                "*"
            ]
        }
    ]
}
```
For more information, see [Using cross-origin resource sharing (CORS)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/cors.html) in the *Amazon S3 User Guide*.
+  For API details, see [GetBucketCors](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/get-bucket-cors.html) in *AWS CLI Command Reference*.

## get-bucket-encryption

<a name="s3_GetBucketEncryption_cli_topic"></a>

The following code example shows how to use get-bucket-encryption.

AWS CLI
To retrieve the server-side encryption configuration for a bucket
The following get-bucket-encryption example retrieves the server-side encryption configuration for the bucket amzn-s3-demo-bucket.

```
aws s3api get-bucket-encryption \
    --bucket {{amzn-s3-demo-bucket}}
```
Output:

```
{
    "ServerSideEncryptionConfiguration": {
        "Rules": [
            {
                "ApplyServerSideEncryptionByDefault": {
                    "SSEAlgorithm": "AES256"
                }
            }
        ]
    }
}
```
For more information, see [Setting default server-side encryption behavior for Amazon S3 buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-encryption.html) in the *Amazon S3 User Guide*.
+  For API details, see [GetBucketEncryption](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/get-bucket-encryption.html) in *AWS CLI Command Reference*.

## get-bucket-intelligent-tiering-configuration

<a name="s3_GetBucketIntelligentTieringConfiguration_cli_topic"></a>

The following code example shows how to use get-bucket-intelligent-tiering-configuration.

AWS CLI
To retrieve an S3 Intelligent-Tiering configuration on a bucket
The following get-bucket-intelligent-tiering-configuration example retrieves an S3 Intelligent-Tiering configuration, named ExampleConfig, on a bucket.

```
aws s3api get-bucket-intelligent-tiering-configuration \
    --bucket {{amzn-s3-demo-bucket}} \
    --id {{ExampleConfig}}
```
Output:

```
{
    "IntelligentTieringConfiguration": {
        "Id": "ExampleConfig2",
        "Filter": {
            "Prefix": "images"
        },
        "Status": "Enabled",
        "Tierings": [
            {
                "Days": 90,
                "AccessTier": "ARCHIVE_ACCESS"
            },
            {
                "Days": 180,
                "AccessTier": "DEEP_ARCHIVE_ACCESS"
            }
        ]
    }
}
```
For more information, see [Using S3 Intelligent-Tiering](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-intelligent-tiering.html) in the *Amazon S3 User Guide*.
+  For API details, see [GetBucketIntelligentTieringConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/get-bucket-intelligent-tiering-configuration.html) in *AWS CLI Command Reference*.
