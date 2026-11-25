---
title: "Amazon S3 examples using AWS CLI: head-bucket"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 examples using AWS CLI: head-bucket."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-19.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-21.md
---

# Amazon S3 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 examples using AWS CLI: head-bucket.

## head-bucket

<a name="s3_HeadBucket_cli_topic"></a>

The following code example shows how to use head-bucket.

AWS CLI
To verify access to a bucket
The following head-bucket example verifies access to a bucket named amzn-s3-demo-bucket.

```
aws s3api head-bucket \
    --bucket {{amzn-s3-demo-bucket}}
```
Output:

```
{
    "BucketArn": "arn:aws:s3:::amzn-s3-demo-bucket",
    "BucketRegion": "us-west-2",
    "AccessPointAlias": false
}
```
If the bucket exists and you have access to it, the output contains the Region of the bucket. Otherwise, an error message will be shown. For example:

```
A client error (404) occurred when calling the HeadBucket operation: Not Found
```
For more information, see [General purpose buckets overview](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingBucket.html) in the *Amazon S3 User Guide*.
+  For API details, see [HeadBucket](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/head-bucket.html) in *AWS CLI Command Reference*.

## head-object

<a name="s3_HeadObject_cli_topic"></a>

The following code example shows how to use head-object.

AWS CLI
To retrieve metadata for an object
The following head-object example retrieves metadata for an object in a bucket named amzn-s3-demo-bucket.

```
aws s3api head-object \
    --bucket {{amzn-s3-demo-bucket}} \
    --key {{index.html}}
```
Output:

```
{
    "AcceptRanges": "bytes",
    "ContentType": "text/html",
    "LastModified": "Thu, 16 Apr 2015 18:19:14 GMT",
    "ContentLength": 77,
    "VersionId": "null",
    "ETag": "\"30a6ec7e1a9ad79c203d05a589c8b400\"",
    "Metadata": {}
}
```
For more information, see [Working with object metadata](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingMetadata.html) in the *Amazon S3 User Guide*.
+  For API details, see [HeadObject](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/head-object.html) in *AWS CLI Command Reference*.

## list-bucket-analytics-configurations

<a name="s3_ListBucketAnalyticsConfigurations_cli_topic"></a>

The following code example shows how to use list-bucket-analytics-configurations.

AWS CLI
To retrieve a list of analytics configurations for a bucket
The following list-bucket-analytics-configurations example retrieves a list of analytics configurations for the specified bucket.

```
aws s3api list-bucket-analytics-configurations \
    --bucket {{amzn-s3-demo-bucket}}
```
Output:

```
{
    "AnalyticsConfigurationList": [
        {
            "StorageClassAnalysis": {},
            "Id": "1"
        }
    ],
    "IsTruncated": false
}
```
For more information, see [Amazon S3 analytics - Storage Class Analysis](https://docs.aws.amazon.com/AmazonS3/latest/userguide/analytics-storage-class.html) in the *Amazon S3 User Guide*.
+  For API details, see [ListBucketAnalyticsConfigurations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/list-bucket-analytics-configurations.html) in *AWS CLI Command Reference*.

## list-bucket-intelligent-tiering-configurations

<a name="s3_ListBucketIntelligentTieringConfigurations_cli_topic"></a>

The following code example shows how to use list-bucket-intelligent-tiering-configurations.

AWS CLI
To retrieve all S3 Intelligent-Tiering configurations on a bucket
The following list-bucket-intelligent-tiering-configurations example retrieves all S3 Intelligent-Tiering configuration on a bucket.

```
aws s3api list-bucket-intelligent-tiering-configurations \
    --bucket {{amzn-s3-demo-bucket}}
```
Output:
