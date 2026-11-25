---
title: "Amazon S3 examples using AWS CLI: sync (cont. 3)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 examples using AWS CLI: sync (cont. 3)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-43.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-45.md
---

# Amazon S3 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 examples using AWS CLI: sync (cont. 3).

## sync (cont. 3)

```
aws s3 sync {{s3://amzn-s3-demo-bucket1}} {{s3://amzn-s3-demo-bucket2}} \
    --source-region {{us-west-2}} \
    --region {{us-east-1}}
```
Output:

```
download: s3://amzn-s3-demo-bucket1/test1.txt to s3://amzn-s3-demo-bucket2/test1.txt
```
Example 8: To sync to an S3 access point
The following sync example syncs the current directory to the access point (myaccesspoint).

```
aws s3 sync {{.}} {{s3://arn:aws:s3:us-west-2:123456789012:accesspoint/myaccesspoint/}}
```
Output:

```
upload: test.txt to s3://arn:aws:s3:us-west-2:123456789012:accesspoint/myaccesspoint/test.txt
upload: test2.txt to s3://arn:aws:s3:us-west-2:123456789012:accesspoint/myaccesspoint/test2.txt
```
Example 9: To sync a local directory to a bucket with tags
The following sync example syncs the current directory to a specified bucket while setting two tags on each uploaded object. Specify --tags once per tag, separating the key and value with a space. Tags are set only on objects that are actually uploaded.

```
aws s3 sync {{.}} {{s3://amzn-s3-demo-bucket}} \
    --tags {{key1}} {{value1}} \
    --tags {{key2}} {{value2}}
```
Output:

```
upload: test.txt to s3://amzn-s3-demo-bucket/test.txt
upload: test2.txt to s3://amzn-s3-demo-bucket/test2.txt
```
For more information, see [Using high-level (s3) commands in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-s3-commands.md) in the *AWS CLI User Guide*.
+  For API details, see [Sync](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/sync.html) in *AWS CLI Command Reference*.

## upload-part-copy

<a name="s3_UploadPartCopy_cli_topic"></a>

The following code example shows how to use upload-part-copy.

AWS CLI
To upload part of an object by copying data from an existing object as the data source
The following upload-part-copy example uploads a part by copying data from an existing object as a data source.

```
aws s3api upload-part-copy \
    --bucket {{amzn-s3-demo-bucket}} \
    --key {{"Map_Data_June.mp4"}} \
    --copy-source {{"amzn-s3-demo-bucket/copy_of_Map_Data_June.mp4"}} \
    --part-number {{1}} \
    --upload-id {{"bq0tdE1CDpWQYRPLHuNG50xAT6pA5D.m_RiBy0ggOH6b13pVRY7QjvLlf75iFdJqp_2wztk5hvpUM2SesXgrzbehG5hViyktrfANpAD0NO.Nk3XREBqvGeZF6U3ipiSm"}}
```
Output:

```
{
    "CopyPartResult": {
        "LastModified": "2019-12-13T23:16:03.000Z",
        "ETag": "\"711470fc377698c393d94aed6305e245\""
    }
}
```
For more information, see [Copying an object using multipart upload](https://docs.aws.amazon.com/AmazonS3/latest/userguide/CopyingObjectsMPUapi.html) in the *Amazon S3 User Guide*.
+  For API details, see [UploadPartCopy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/upload-part-copy.html) in *AWS CLI Command Reference*.
