---
title: "Amazon S3 examples using AWS CLI: copy-object"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 examples using AWS CLI: copy-object."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-3.md
---

# Amazon S3 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 examples using AWS CLI: copy-object.

## copy-object

<a name="s3_CopyObject_cli_topic"></a>

The following code example shows how to use copy-object.

AWS CLI
To copy an object
The following copy-object example copies an object from bucket-1 to amzn-s3-demo-bucket2.

```
aws s3api copy-object \
    --copy-source {{bucket-1/test.txt}} \
    --key {{test.txt}} \
    --bucket {{amzn-s3-demo-bucket2}}
```
Output:

```
{
    "CopyObjectResult": {
        "LastModified": "2015-11-10T01:07:25.000Z",
        "ETag": "\"589c8b79c230a6ecd5a7e1d040a9a030\""
    },
    "VersionId": "YdnYvTCVDqRRFA.NFJjy36p0hxifMlkA"
}
```
For more information, see [Copying, moving, and renaming objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/copy-object.html) in the *Amazon S3 User Guide*.
+  For API details, see [CopyObject](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/copy-object.html) in *AWS CLI Command Reference*.

## cp

<a name="s3_Cp_cli_topic"></a>

The following code example shows how to use cp.

AWS CLI
Example 1: To copy a local file to S3
The following cp example copies a single file to a specified bucket and key.

```
aws s3 cp {{test.txt}} {{s3://amzn-s3-demo-bucket/test2.txt}}
```
Output:

```
upload: test.txt to s3://amzn-s3-demo-bucket/test2.txt
```
Example 2: To copy a local file to S3 with an expiration date
The following cp example copies a single file to a specified bucket and key that expires at the specified ISO 8601 timestamp.

```
aws s3 cp {{test.txt}} {{s3://amzn-s3-demo-bucket/test2.txt}} \
    --expires {{2014-10-01T20:30:00Z}}
```
Output:

```
upload: test.txt to s3://amzn-s3-demo-bucket/test2.txt
```
Example 3: To copy a file from S3 to S3
The following cp example copies a single S3 object to a specified bucket and key.

```
aws s3 cp {{s3://amzn-s3-demo-bucket/test.txt}} {{s3://amzn-s3-demo-bucket/test2.txt}}
```
Output:

```
copy: s3://amzn-s3-demo-bucket/test.txt to s3://amzn-s3-demo-bucket/test2.txt
```
Example 4: To copy an S3 object to a local file
The following cp example copies a single object to a specified file locally.

```
aws s3 cp {{s3://amzn-s3-demo-bucket/test.txt}} {{test2.txt}}
```
Output:

```
download: s3://amzn-s3-demo-bucket/test.txt to test2.txt
```
Example 5: To copy an S3 object from one bucket to another
The following cp example copies a single object to a specified bucket while retaining its original name.

```
aws s3 cp {{s3://amzn-s3-demo-bucket/test.txt}} {{s3://amzn-s3-demo-bucket2/}}
```
Output:

```
copy: s3://amzn-s3-demo-bucket/test.txt to s3://amzn-s3-demo-bucket2/test.txt
```
Example 6: To recursively copy S3 objects to a local directory
The following cp example recursively copies all objects under a specified prefix and bucket to a specified directory when passed with the parameter --recursive. In this example, the bucket amzn-s3-demo-bucket has the objects test1.txt and test2.txt.
