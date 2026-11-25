---
title: "Amazon S3 examples using AWS CLI: delete-bucket-policy"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 examples using AWS CLI: delete-bucket-policy."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-9.md
---

# Amazon S3 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 examples using AWS CLI: delete-bucket-policy.

## delete-bucket-policy

<a name="s3_DeleteBucketPolicy_cli_topic"></a>

The following code example shows how to use delete-bucket-policy.

AWS CLI
To delete a bucket policy
The following delete-bucket-policy example deletes a bucket policy from a bucket named amzn-s3-demo-bucket.

```
aws s3api delete-bucket-policy \
    --bucket {{amzn-s3-demo-bucket}}
```
This command produces no output.
For more information, see [Bucket policies for Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-policies.html) in the *Amazon S3 User Guide*.
+  For API details, see [DeleteBucketPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/delete-bucket-policy.html) in *AWS CLI Command Reference*.

## delete-bucket-replication

<a name="s3_DeleteBucketReplication_cli_topic"></a>

The following code example shows how to use delete-bucket-replication.

AWS CLI
To delete the replication configuration of a bucket
The following delete-bucket-replication example deletes a replication configuration from a bucket named amzn-s3-demo-bucket.

```
aws s3api delete-bucket-replication \
    --bucket {{amzn-s3-demo-bucket}}
```
This command produces no output.
For more information, see [Replicating objects within and across Regions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication.html) in the *Amazon S3 User Guide*.
+  For API details, see [DeleteBucketReplication](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/delete-bucket-replication.html) in *AWS CLI Command Reference*.

## delete-bucket-tagging

<a name="s3_DeleteBucketTagging_cli_topic"></a>

The following code example shows how to use delete-bucket-tagging.

AWS CLI
To delete the tagging configuration of a bucket
The following delete-bucket-tagging example deletes a tagging configuration from a bucket named amzn-s3-demo-bucket.

```
aws s3api delete-bucket-tagging \
    --bucket {{amzn-s3-demo-bucket}}
```
This command produces no output.
For more information, see [Using cost allocation S3 bucket tags](https://docs.aws.amazon.com/AmazonS3/latest/userguide/CostAllocTagging.html) in the *Amazon S3 User Guide*.
+  For API details, see [DeleteBucketTagging](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/delete-bucket-tagging.html) in *AWS CLI Command Reference*.

## delete-bucket-website

<a name="s3_DeleteBucketWebsite_cli_topic"></a>

The following code example shows how to use delete-bucket-website.

AWS CLI
To delete the website configuration of a bucket
The following delete-bucket-website example deletes a website configuration from a bucket named amzn-s3-demo-bucket.

```
aws s3api delete-bucket-website \
    --bucket {{amzn-s3-demo-bucket}}
```
This command produces no output.
For more information, see [Hosting a static website using Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/WebsiteHosting.html) in the *Amazon S3 User Guide*.
+  For API details, see [DeleteBucketWebsite](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/delete-bucket-website.html) in *AWS CLI Command Reference*.

## delete-bucket

<a name="s3_DeleteBucket_cli_topic"></a>

The following code example shows how to use delete-bucket.

AWS CLI
To delete a bucket
The following delete-bucket example deletes a bucket named amzn-s3-demo-bucket.

```
aws s3api delete-bucket \
    --bucket {{amzn-s3-demo-bucket}}
```
This command produces no output.
For more information, see [Deleting a general purpose bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/delete-bucket.html) in the *Amazon S3 User Guide*.
+  For API details, see [DeleteBucket](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/delete-bucket.html) in *AWS CLI Command Reference*.
