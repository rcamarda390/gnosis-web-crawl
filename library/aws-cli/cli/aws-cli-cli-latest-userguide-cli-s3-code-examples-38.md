---
title: "Amazon S3 examples using AWS CLI: put-bucket-tagging"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 examples using AWS CLI: put-bucket-tagging."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-37.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-39.md
---

# Amazon S3 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 examples using AWS CLI: put-bucket-tagging.

## put-bucket-tagging

<a name="s3_PutBucketTagging_cli_topic"></a>

The following code example shows how to use put-bucket-tagging.

AWS CLI
To apply a tagging configuration to a bucket
The following put-bucket-tagging example applies a tagging configuration to a bucket named amzn-s3-demo-bucket.

```
aws s3api put-bucket-tagging \
    --bucket {{amzn-s3-demo-bucket}} \
    --tagging {{file://tagging.json}}
```
This command produces no output.
The file tagging.json is a JSON document in the current folder that specifies tags.
Contents of tagging.json:

```
{
    "TagSet": [
        {
            "Key": "organization",
            "Value": "marketing"
        }
    ]
}
```
Alternatively, apply a tagging configuration to amzn-s3-demo-bucket directly from the command line.

```
aws s3api put-bucket-tagging \
    --bucket {{amzn-s3-demo-bucket}} \
    --tagging '{{TagSet=[{Key=organization,Value=marketing}]}}'
```
This command produces no output.
For more information, see [Using cost allocation S3 bucket tags](https://docs.aws.amazon.com/AmazonS3/latest/userguide/CostAllocTagging.html) in the *Amazon S3 User Guide*.
+  For API details, see [PutBucketTagging](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/put-bucket-tagging.html) in *AWS CLI Command Reference*.

## put-bucket-versioning

<a name="s3_PutBucketVersioning_cli_topic"></a>

The following code example shows how to use put-bucket-versioning.

AWS CLI
To enable versioning on a bucket
The following put-bucket-versioning example enables versioning on a bucket named amzn-s3-demo-bucket.

```
aws s3api put-bucket-versioning \
    --bucket {{amzn-s3-demo-bucket}} \
    --versioning-configuration {{Status=Enabled}}
```
This command produces no output.
The following command enables versioning and uses an MFA code.

```
aws s3api put-bucket-versioning \
    --bucket {{amzn-s3-demo-bucket}} \
    --versioning-configuration {{Status=Enabled}} \
    --mfa {{"SERIAL 123456"}}
```
This command produces no output.
For more information, see [Retaining multiple versions of objects with S3 Versioning](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html) in the *Amazon S3 User Guide*.
+  For API details, see [PutBucketVersioning](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/put-bucket-versioning.html) in *AWS CLI Command Reference*.

## put-bucket-website

<a name="s3_PutBucketWebsite_cli_topic"></a>

The following code example shows how to use put-bucket-website.

AWS CLI
To apply a static website configuration to a bucket
The following put-bucket-website example applies a static website configuration to a bucket named amzn-s3-demo-bucket.

```
aws s3api put-bucket-website \
    --bucket {{amzn-s3-demo-bucket}} \
    --website-configuration {{file://website.json}}
```
This command produces no output.
The file website.json is a JSON document in the current folder that specifies index and error pages for the website.
Contents of website.json:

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
+  For API details, see [PutBucketWebsite](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/put-bucket-website.html) in *AWS CLI Command Reference*.
