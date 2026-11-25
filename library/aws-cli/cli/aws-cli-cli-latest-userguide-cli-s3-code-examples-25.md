---
title: "Amazon S3 examples using AWS CLI: list-parts"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 examples using AWS CLI: list-parts."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-24.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-26.md
---

# Amazon S3 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 examples using AWS CLI: list-parts.

## list-parts

<a name="s3_ListParts_cli_topic"></a>

The following code example shows how to use list-parts.

AWS CLI
To list the uploaded parts of a multipart upload
The following list-parts example lists all of the parts that have been uploaded for a multipart upload with key multipart/01 in the bucket amzn-s3-demo-bucket.

```
aws s3api list-parts \
    --bucket {{amzn-s3-demo-bucket}} \
    --key '{{multipart/01}}' \
    --upload-id {{dfRtDYU0WWCCcH43C3WFbkRONycyCpTJJvxu2i5GYkZljF.Yxwh6XG7WfS2vC4to6HiV6Yjlx.cph0gtNBtJ8P3URCSbB7rjxI5iEwVDmgaXZOGgkk5nVTW16HOQ5l0R}}
```
Output:

```
{
    "Owner": {
        "DisplayName": "aws-account-name",
        "ID": "100719349fc3b6dcd7c820a124bf7aecd408092c3d7b51b38494939801fc248b"
    },
    "Initiator": {
        "DisplayName": "username",
        "ID": "arn:aws:iam::0123456789012:user/username"
    },
    "Parts": [
        {
            "LastModified": "2015-06-02T18:07:35.000Z",
            "PartNumber": 1,
            "ETag": "\"e868e0f4719e394144ef36531ee6824c\"",
            "Size": 5242880
        },
        {
            "LastModified": "2015-06-02T18:07:42.000Z",
            "PartNumber": 2,
            "ETag": "\"6bb2b12753d66fe86da4998aa33fffb0\"",
            "Size": 5242880
        },
        {
            "LastModified": "2015-06-02T18:07:47.000Z",
            "PartNumber": 3,
            "ETag": "\"d0a0112e841abec9c9ec83406f0159c8\"",
            "Size": 5242880
        }
    ],
    "StorageClass": "STANDARD"
}
```
For more information, see [Uploading and copying objects using multipart upload in Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpuoverview.html) in the *Amazon S3 User Guide*.
+  For API details, see [ListParts](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/list-parts.html) in *AWS CLI Command Reference*.

## ls

<a name="s3_Ls_cli_topic"></a>

The following code example shows how to use ls.

AWS CLI
Example 1: To list all user owned buckets
The following ls example lists all of the buckets owned by the user. In this example, the user owns the buckets amzn-s3-demo-bucket and amzn-s3-demo-bucket2. The timestamp is the date the bucket was created, shown in your machine's time zone. This date can change when making changes to your bucket, such as editing its bucket policy. Note if s3:// is used for the path argument <S3Uri>, it will list all of the buckets as well.

```
aws s3 ls
```
Output:

```
2013-07-11 17:08:50 amzn-s3-demo-bucket
2013-07-24 14:55:44 amzn-s3-demo-bucket2
```
Example 2: To list all prefixes and objects in a bucket
The following ls example lists objects and common prefixes under a specified bucket and prefix. In this example, the user owns the bucket amzn-s3-demo-bucket with the objects test.txt and somePrefix/test.txt. The LastWriteTime and Length are arbitrary. Note that since the ls command has no interaction with the local filesystem, the s3:// URI scheme is not required to resolve ambiguity and may be omitted.

```
aws s3 ls {{s3://amzn-s3-demo-bucket}}
```
Output:

```
                           PRE somePrefix/
2013-07-25 17:06:27         88 test.txt
```
Example 3: To list all prefixes and objects in a specific bucket and prefix
The following ls example lists objects and common prefixes under a specified bucket and prefix. However, there are no objects nor common prefixes under the specified bucket and prefix.

```
aws s3 ls {{s3://amzn-s3-demo-bucket/noExistPrefix}}
```
Output:

```
None
```
Example 4: To recursively list all prefixes and objects in a bucket
The following ls example recursively lists objects in a bucket. Rather than showing PRE dirname/ in the output, all the content in a bucket will be listed in order.

```
aws s3 ls {{s3://amzn-s3-demo-bucket}} \
    --recursive
```
Output:
