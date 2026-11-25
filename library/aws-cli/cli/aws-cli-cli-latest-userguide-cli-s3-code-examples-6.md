---
title: "Amazon S3 examples using AWS CLI: delete-bucket-analytics-configuration"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 examples using AWS CLI: delete-bucket-analytics-configuration."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-7.md
---

# Amazon S3 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 examples using AWS CLI: delete-bucket-analytics-configuration.

## delete-bucket-analytics-configuration

<a name="s3_DeleteBucketAnalyticsConfiguration_cli_topic"></a>

The following code example shows how to use delete-bucket-analytics-configuration.

AWS CLI
To delete an analytics configuration for a bucket
The following delete-bucket-analytics-configuration example removes the analytics configuration for the specified bucket and ID.

```
aws s3api delete-bucket-analytics-configuration \
    --bucket {{amzn-s3-demo-bucket}} \
    --id {{1}}
```
This command produces no output.
For more information, see [Amazon S3 analytics - Storage Class Analysis](https://docs.aws.amazon.com/AmazonS3/latest/userguide/analytics-storage-class.html) in the *Amazon S3 User Guide*.
+  For API details, see [DeleteBucketAnalyticsConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/delete-bucket-analytics-configuration.html) in *AWS CLI Command Reference*.

## delete-bucket-cors

<a name="s3_DeleteBucketCors_cli_topic"></a>

The following code example shows how to use delete-bucket-cors.

AWS CLI
To delete the CORS configuration of a bucket
The following delete-bucket-cors example deletes a Cross-Origin Resource Sharing configuration from a bucket named amzn-s3-demo-bucket.

```
aws s3api delete-bucket-cors \
    --bucket {{amzn-s3-demo-bucket}}
```
This command produces no output.
For more information, see [Using cross-origin resource sharing (CORS)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/cors.html) in the *Amazon S3 User Guide*.
+  For API details, see [DeleteBucketCors](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/delete-bucket-cors.html) in *AWS CLI Command Reference*.

## delete-bucket-encryption

<a name="s3_DeleteBucketEncryption_cli_topic"></a>

The following code example shows how to use delete-bucket-encryption.

AWS CLI
To delete the server-side encryption configuration of a bucket
The following delete-bucket-encryption example deletes the server-side encryption configuration of the specified bucket.

```
aws s3api delete-bucket-encryption \
    --bucket {{amzn-s3-demo-bucket}}
```
This command produces no output.
For more information, see [Setting default server-side encryption behavior for Amazon S3 buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-encryption.html) in the *Amazon S3 User Guide*.
+  For API details, see [DeleteBucketEncryption](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/delete-bucket-encryption.html) in *AWS CLI Command Reference*.

## delete-bucket-intelligent-tiering-configuration

<a name="s3_DeleteBucketIntelligentTieringConfiguration_cli_topic"></a>

The following code example shows how to use delete-bucket-intelligent-tiering-configuration.

AWS CLI
To remove an S3 Intelligent-Tiering configuration on a bucket
The following delete-bucket-intelligent-tiering-configuration example removes an S3 Intelligent-Tiering configuration, named ExampleConfig, on a bucket.

```
aws s3api delete-bucket-intelligent-tiering-configuration \
    --bucket {{amzn-s3-demo-bucket}} \
    --id {{ExampleConfig}}
```
This command produces no output.
For more information, see [Using S3 Intelligent-Tiering](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-intelligent-tiering.html) in the *Amazon S3 User Guide*.
+  For API details, see [DeleteBucketIntelligentTieringConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/delete-bucket-intelligent-tiering-configuration.html) in *AWS CLI Command Reference*.
