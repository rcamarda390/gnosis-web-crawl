---
title: "Amazon S3 examples using AWS CLI: put-object-tagging"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 examples using AWS CLI: put-object-tagging."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-39.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-41.md
---

# Amazon S3 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 examples using AWS CLI: put-object-tagging.

## put-object-tagging

<a name="s3_PutObjectTagging_cli_topic"></a>

The following code example shows how to use put-object-tagging.

AWS CLI
To set a tag on an object
The following put-object-tagging example sets a tag with the key designation and the value confidential on the specified object.

```
aws s3api put-object-tagging \
    --bucket {{amzn-s3-demo-bucket}} \
    --key {{doc1.rtf}} \
    --tagging '{{{"TagSet": [{ "Key": "designation", "Value": "confidential" }]}}}'
```
This command produces no output.
For more information, see [Tagging your objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-tagging.html) in the *Amazon S3 User Guide*.
The following put-object-tagging example sets multiple tags sets on the specified object.

```
aws s3api put-object-tagging \
    --bucket {{amzn-s3-demo-bucket}} \
    --key {{doc3.rtf}} \
    --tagging '{{{"TagSet": [{ "Key": "designation", "Value": "confidential" }, { "Key": "department", "Value": "finance" }, { "Key": "team", "Value": "payroll" } ]}}}'
```
This command produces no output.
For more information, see [Tagging your objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-tagging.html) in the *Amazon S3 User Guide*.
+  For API details, see [PutObjectTagging](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/put-object-tagging.html) in *AWS CLI Command Reference*.

## put-object

<a name="s3_PutObject_cli_topic"></a>

The following code example shows how to use put-object.

AWS CLI
Example 1: To upload an object to Amazon S3
The following put-object example uploads an object to Amazon S3.

```
aws s3api put-object \
    --bucket {{amzn-s3-demo-bucket}} \
    --key {{my-dir/MySampleImage.png}} \
    --body {{MySampleImage.png}}
```
Output:

```
{
    "ETag": "\"6805f2cfc46c0f04559748bb039d69ae\"",
    "ChecksumCRC64NVME": "Kd3SA7ZjkPE=",
    "ChecksumType": "FULL_OBJECT",
    "ServerSideEncryption": "AES256"
}
```
For more information, see [Uploading objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/upload-objects.html) in the *Amazon S3 User Guide*.
Example 2: To upload a video file to Amazon S3
The following put-object example uploads a video file.

```
aws s3api put-object \
    --bucket {{amzn-s3-demo-bucket}} \
    --key {{my-dir/big-video-file.mp4}} \
    --body {{/media/videos/f-sharp-3-data-services.mp4}}
```
Output:

```
{
    "ETag": "\"9c8b9f2a5e4d3c2b1a0f9e8d7c6b5a49\"",
    "ChecksumCRC64NVME": "bS5l2pLqN0A=",
    "ChecksumType": "FULL_OBJECT",
    "ServerSideEncryption": "AES256"
}
```
For more information, see [Uploading objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/upload-objects.html) in the *Amazon S3 User Guide*.
+  For API details, see [PutObject](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/put-object.html) in *AWS CLI Command Reference*.

## put-public-access-block

<a name="s3_PutPublicAccessBlock_cli_topic"></a>

The following code example shows how to use put-public-access-block.

AWS CLI
To set the block public access configuration for a bucket
The following put-public-access-block example sets a restrictive block public access configuration for the specified bucket.

```
aws s3api put-public-access-block \
    --bucket {{amzn-s3-demo-bucket}} \
    --public-access-block-configuration {{"BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true"}}
```
This command produces no output.
For more information, see [Blocking public access to your Amazon S3 storage](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html) in the *Amazon S3 User Guide*.
+  For API details, see [PutPublicAccessBlock](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/put-public-access-block.html) in *AWS CLI Command Reference*.
