---
title: "Amazon S3 examples using AWS CLI: list-bucket-metrics-configurations"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 examples using AWS CLI: list-bucket-metrics-configurations."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-21.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-23.md
---

# Amazon S3 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 examples using AWS CLI: list-bucket-metrics-configurations.

## list-bucket-metrics-configurations

<a name="s3_ListBucketMetricsConfigurations_cli_topic"></a>

The following code example shows how to use list-bucket-metrics-configurations.

AWS CLI
To retrieve a list of metrics configurations for a bucket
The following list-bucket-metrics-configurations example retrieves a list of metrics configurations for the specified bucket.

```
aws s3api list-bucket-metrics-configurations \
    --bucket {{amzn-s3-demo-bucket}}
```
Output:

```
{
    "IsTruncated": false,
    "MetricsConfigurationList": [
        {
            "Filter": {
                "Prefix": "logs"
            },
            "Id": "123"
        },
        {
            "Filter": {
                "Prefix": "tmp"
            },
            "Id": "234"
        }
    ]
}
```
For more information, see [CloudWatch metrics configurations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/metrics-configurations.html) in the *Amazon S3 User Guide*.
+  For API details, see [ListBucketMetricsConfigurations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/list-bucket-metrics-configurations.html) in *AWS CLI Command Reference*.

## list-buckets

<a name="s3_ListBuckets_cli_topic"></a>

The following code example shows how to use list-buckets.

AWS CLI
To list the names of all your Amazon S3 buckets
The following list-buckets example displays the names of all your Amazon S3 buckets (across all regions).

```
aws s3api list-buckets \
    --query {{"Buckets[].Name"}}
```
Output:

```
[
    "amzn-s3-demo-bucket1",
    "amzn-s3-demo-bucket2"
]
```
The query option filters the output of list-buckets down to only the bucket names.
For more information, see [General purpose buckets overview](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingBucket.html) in the *Amazon S3 User Guide*.
+  For API details, see [ListBuckets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/list-buckets.html) in *AWS CLI Command Reference*.

## list-multipart-uploads

<a name="s3_ListMultipartUploads_cli_topic"></a>

The following code example shows how to use list-multipart-uploads.

AWS CLI
To list the active multipart uploads for a bucket
The following list-multipart-uploads example lists all of the active multipart uploads for a bucket named amzn-s3-demo-bucket.

```
aws s3api list-multipart-uploads \
    --bucket {{amzn-s3-demo-bucket}}
```
Output:

```
{
    "Uploads": [
        {
            "Initiator": {
                "DisplayName": "username",
                "ID": "arn:aws:iam::0123456789012:user/username"
            },
            "Initiated": "2015-06-02T18:01:30.000Z",
            "UploadId": "dfRtDYU0WWCCcH43C3WFbkRONycyCpTJJvxu2i5GYkZljF.Yxwh6XG7WfS2vC4to6HiV6Yjlx.cph0gtNBtJ8P3URCSbB7rjxI5iEwVDmgaXZOGgkk5nVTW16HOQ5l0R",
            "StorageClass": "STANDARD",
            "Key": "multipart/01",
            "Owner": {
                "DisplayName": "aws-account-name",
                "ID": "100719349fc3b6dcd7c820a124bf7aecd408092c3d7b51b38494939801fc248b"
            }
        }
    ],
    "CommonPrefixes": []
}
```
In progress multipart uploads incur storage costs in Amazon S3. Complete or abort an active multipart upload to remove its parts from your account.
For more information, see [Uploading and copying objects using multipart upload in Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpuoverview.html) in the *Amazon S3 User Guide*.
+  For API details, see [ListMultipartUploads](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/list-multipart-uploads.html) in *AWS CLI Command Reference*.

## list-object-versions

<a name="s3_ListObjectVersions_cli_topic"></a>

The following code example shows how to use list-object-versions.

AWS CLI
To retrieve version information for an object
The following list-object-versions example retrieves version information for an object in a bucket named amzn-s3-demo-bucket.

```
aws s3api list-object-versions \
    --bucket {{amzn-s3-demo-bucket}} \
    --prefix {{index.html}}
```
Output:
