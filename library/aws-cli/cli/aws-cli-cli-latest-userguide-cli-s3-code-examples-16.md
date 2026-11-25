---
title: "Amazon S3 examples using AWS CLI: get-bucket-request-payment"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 examples using AWS CLI: get-bucket-request-payment."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-15.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-17.md
---

# Amazon S3 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 examples using AWS CLI: get-bucket-request-payment.

## get-bucket-request-payment

<a name="s3_GetBucketRequestPayment_cli_topic"></a>

The following code example shows how to use get-bucket-request-payment.

AWS CLI
To retrieve the request payment configuration for a bucket
The following get-bucket-request-payment example retrieves the requester pays configuration for the specified bucket.

```
aws s3api get-bucket-request-payment \
    --bucket {{amzn-s3-demo-bucket}}
```
Output:

```
{
    "Payer": "BucketOwner"
}
```
For more information, see [Using Requester Pays general purpose buckets for storage transfers and usage](https://docs.aws.amazon.com/AmazonS3/latest/userguide/RequesterPaysBuckets.html) in the *Amazon S3 User Guide*.
+  For API details, see [GetBucketRequestPayment](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/get-bucket-request-payment.html) in *AWS CLI Command Reference*.

## get-bucket-tagging

<a name="s3_GetBucketTagging_cli_topic"></a>

The following code example shows how to use get-bucket-tagging.

AWS CLI
To retrieve the tagging configuration of a bucket
The following get-bucket-tagging example retrieves the tagging configuration for a bucket named amzn-s3-demo-bucket.

```
aws s3api get-bucket-tagging \
    --bucket {{amzn-s3-demo-bucket}}
```
Output:

```
{
    "TagSet": [
        {
            "Value": "marketing",
            "Key": "organization"
        }
    ]
}
```
For more information, see [Using cost allocation S3 bucket tags](https://docs.aws.amazon.com/AmazonS3/latest/userguide/CostAllocTagging.html) in the *Amazon S3 User Guide*.
+  For API details, see [GetBucketTagging](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/get-bucket-tagging.html) in *AWS CLI Command Reference*.

## get-bucket-versioning

<a name="s3_GetBucketVersioning_cli_topic"></a>

The following code example shows how to use get-bucket-versioning.

AWS CLI
To retrieve the versioning configuration of a bucket
The following get-bucket-versioning example retrieves the versioning configuration for a bucket named amzn-s3-demo-bucket.

```
aws s3api get-bucket-versioning \
    --bucket {{amzn-s3-demo-bucket}}
```
Output:

```
{
    "Status": "Enabled"
}
```
For more information, see [Retaining multiple versions of objects with S3 Versioning](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html) in the *Amazon S3 User Guide*.
+  For API details, see [GetBucketVersioning](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/get-bucket-versioning.html) in *AWS CLI Command Reference*.

## get-bucket-website

<a name="s3_GetBucketWebsite_cli_topic"></a>

The following code example shows how to use get-bucket-website.

AWS CLI
To retrieve the website configuration of a bucket
The following get-bucket-website example retrieves the static website configuration for a bucket named amzn-s3-demo-bucket.

```
aws s3api get-bucket-website \
    --bucket {{amzn-s3-demo-bucket}}
```
Output:

```
{
    "IndexDocument": {
        "Suffix": "index.html"
    },
    "ErrorDocument": {
        "Key": "error.html"
    }
}
```
For more information, see [Hosting a static website using Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/WebsiteHosting.html) in the *Amazon S3 User Guide*.
+  For API details, see [GetBucketWebsite](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/get-bucket-website.html) in *AWS CLI Command Reference*.
