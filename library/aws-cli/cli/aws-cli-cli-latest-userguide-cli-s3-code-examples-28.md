---
title: "Amazon S3 examples using AWS CLI: mv (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 examples using AWS CLI: mv (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-27.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-29.md
---

# Amazon S3 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 examples using AWS CLI: mv (cont. 2).

## mv (cont. 2)

```
aws s3 mv {{file.txt}} {{s3://amzn-s3-demo-bucket/}} \
    --grants {{read=uri=http://acs.amazonaws.com/groups/global/AllUsers}} {{full=emailaddress=user@example.com}}
```
Output:

```
move: file.txt to s3://amzn-s3-demo-bucket/file.txt
```
Example 10: To move a file to an S3 access point
The following mv example moves a single file named mydoc.txt to the access point named myaccesspoint at the key named mykey.

```
aws s3 mv {{mydoc.txt}} {{s3://arn:aws:s3:us-west-2:123456789012:accesspoint/myaccesspoint/mykey}}
```
Output:

```
move: mydoc.txt to s3://arn:aws:s3:us-west-2:123456789012:accesspoint/myaccesspoint/mykey
```
Example 11: To move a file with tags
The following mv example moves a single file (file.txt) to a specified bucket and key while setting two tags on the object. Specify --tags once per tag, separating the key and value with a space. Tags are supported only when transferring from a local path to S3.

```
aws s3 mv {{file.txt}} {{s3://amzn-s3-demo-bucket/file.txt}} \
    --tags {{key1}} {{value1}} \
    --tags {{key2}} {{value2}}
```
Output:

```
move: file.txt to s3://amzn-s3-demo-bucket/file.txt
```
For more information, see [Using high-level (s3) commands in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-s3-commands.md) in the *AWS CLI User Guide*.
+  For API details, see [Mv](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/mv.html) in *AWS CLI Command Reference*.

## presign

<a name="s3_Presign_cli_topic"></a>

The following code example shows how to use presign.

AWS CLI
Example 1: To create a pre-signed URL with the default one hour lifetime that links to an object in an S3 bucket
The following presign example generates a pre-signed URL for a specified bucket and key that is valid for one hour.

```
aws s3 presign {{s3://amzn-s3-demo-bucket/test2.txt}}
```
Output:

```
https://amzn-s3-demo-bucket.s3.us-west-2.amazonaws.com/key?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=AKIAEXAMPLE123456789%2F20210621%2Fus-west-2%2Fs3%2Faws4_request&X-Amz-Date=20210621T041609Z&X-Amz-Expires=3600&X-Amz-SignedHeaders=host&X-Amz-Signature=EXAMPLE1234494d5fba3fed607f98018e1dfc62e2529ae96d844123456
```
Example 2: To create a pre-signed URL with a custom lifetime that links to an object in an S3 bucket
The following presign example generates a pre-signed URL for a specified bucket and key that is valid for one week.

```
aws s3 presign {{s3://amzn-s3-demo-bucket/test2.txt}} \
    --expires-in {{604800}}
```
Output:

```
https://amzn-s3-demo-bucket.s3.us-west-2.amazonaws.com/key?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=AKIAEXAMPLE123456789%2F20210621%2Fus-west-2%2Fs3%2Faws4_request&X-Amz-Date=20210621T041609Z&X-Amz-Expires=604800&X-Amz-SignedHeaders=host&X-Amz-Signature=EXAMPLE1234494d5fba3fed607f98018e1dfc62e2529ae96d844123456
```
For more information, see [Share an Object with Others](https://docs.aws.amazon.com/AmazonS3/latest/dev/ShareObjectPreSignedURL.html) in the *Amazon S3 Developer Guide*.
+  For API details, see [Presign](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/presign.html) in *AWS CLI Command Reference*.

## put-bucket-accelerate-configuration

<a name="s3_PutBucketAccelerateConfiguration_cli_topic"></a>

The following code example shows how to use put-bucket-accelerate-configuration.

AWS CLI
To set the accelerate configuration of a bucket
The following put-bucket-accelerate-configuration example enables the accelerate configuration for the specified bucket.

```
aws s3api put-bucket-accelerate-configuration \
    --bucket {{amzn-s3-demo-bucket}} \
    --accelerate-configuration {{Status=Enabled}}
```
This command produces no output.
For more information, see [Configuring fast, secure file transfers using Amazon S3 Transfer Acceleration](https://docs.aws.amazon.com/AmazonS3/latest/userguide/transfer-acceleration.html) in the *Amazon S3 User Guide*.
+  For API details, see [PutBucketAccelerateConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/put-bucket-accelerate-configuration.html) in *AWS CLI Command Reference*.
