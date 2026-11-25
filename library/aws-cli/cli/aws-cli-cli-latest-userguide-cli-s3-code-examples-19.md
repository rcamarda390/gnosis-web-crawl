---
title: "Amazon S3 examples using AWS CLI: get-object-torrent"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 examples using AWS CLI: get-object-torrent."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-18.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-20.md
---

# Amazon S3 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 examples using AWS CLI: get-object-torrent.

## get-object-torrent

<a name="s3_GetObjectTorrent_cli_topic"></a>

The following code example shows how to use get-object-torrent.

AWS CLI
To create a torrent for an object
The following get-object-torrent example creates a torrent for an object in a bucket named amzn-s3-demo-bucket.

```
aws s3api get-object-torrent {{large-video-file.torrent}} \
    --bucket {{amzn-s3-demo-bucket}} \
    --key {{large-video-file.mp4}}
```
This command produces no output.
The torrent file is saved locally in the current folder. Note that the output filename (large-video-file.torrent) is specified without an option name.
For more information, see [Working with objects in Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/uploading-downloading-objects.html) in the *Amazon S3 User Guide*.
+  For API details, see [GetObjectTorrent](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/get-object-torrent.html) in *AWS CLI Command Reference*.

## get-object

<a name="s3_GetObject_cli_topic"></a>

The following code example shows how to use get-object.

AWS CLI
Example 1: To download an object
The following get-object example downloads an object from Amazon S3.

```
aws s3api get-object {{my_images.tar.bz2}} \
    --bucket {{amzn-s3-demo-bucket}} \
    --key {{dir/my_images.tar.bz2}}
```
Output:

```
{
    "AcceptRanges": "bytes",
    "LastModified": "2015-04-16T18:19:14+00:00",
    "ContentLength": 3191,
    "ETag": "\"30a6ec7e1a9ad79c203d05a589c8b400\"",
    "ContentType": "binary/octet-stream",
    "ServerSideEncryption": "AES256",
    "Metadata": {}
}
```
Note that the outfile parameter is specified without an option name such as "--outfile".
Example 2: To download a specific byte range from an object
The following get-object example uses --range to download a specific byte range from an object. Note the byte ranges need to be prefixed with "bytes=".

```
aws s3api get-object {{my_data_range}} \
    --bucket {{amzn-s3-demo-bucket}} \
    --key {{dir/my_data}} \
    --range {{bytes=8888-9999}}
```
Output:

```
{
    "AcceptRanges": "bytes",
    "LastModified": "2015-04-16T18:21:07+00:00",
    "ContentLength": 1112,
    "ETag": "\"0db5e5a2c4f0b9d3e1f6a7b8c9d0e1f2\"",
    "ContentRange": "bytes 8888-9999/20000",
    "ContentType": "binary/octet-stream",
    "ServerSideEncryption": "AES256",
    "Metadata": {}
}
```
For more information, see [Downloading objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/download-objects.html) in the *Amazon S3 User Guide*.
+  For API details, see [GetObject](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/get-object.html) in *AWS CLI Command Reference*.

## get-public-access-block

<a name="s3_GetPublicAccessBlock_cli_topic"></a>

The following code example shows how to use get-public-access-block.

AWS CLI
To set or modify the block public access configuration for a bucket
The following get-public-access-block example displays the block public access configuration for the specified bucket.

```
aws s3api get-public-access-block \
    --bucket {{amzn-s3-demo-bucket}}
```
Output:

```
{
    "PublicAccessBlockConfiguration": {
        "IgnorePublicAcls": true,
        "BlockPublicPolicy": true,
        "BlockPublicAcls": true,
        "RestrictPublicBuckets": true
    }
}
```
For more information, see [Configuring block public access settings for your S3 buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/configuring-block-public-access-bucket.html) in the *Amazon S3 User Guide*.
+  For API details, see [GetPublicAccessBlock](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/get-public-access-block.html) in *AWS CLI Command Reference*.
