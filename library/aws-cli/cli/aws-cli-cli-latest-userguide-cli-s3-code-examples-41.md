---
title: "Amazon S3 examples using AWS CLI: rb"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 examples using AWS CLI: rb."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-40.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-42.md
---

# Amazon S3 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 examples using AWS CLI: rb.

## rb

<a name="s3_Rb_cli_topic"></a>

The following code example shows how to use rb.

AWS CLI
Example 1: To delete a bucket
The following rb example removes a bucket. In this example, the user's bucket is amzn-s3-demo-bucket. Note that the bucket must be empty in order to remove it.

```
aws s3 rb {{s3://amzn-s3-demo-bucket}}
```
Output:

```
remove_bucket: amzn-s3-demo-bucket
```
Example 2: To force delete a bucket
The following rb example uses the --force parameter to first remove all of the objects in the bucket and then remove the bucket itself. In this example, the user's bucket is amzn-s3-demo-bucket and the objects in amzn-s3-demo-bucket are test1.txt and test2.txt.

```
aws s3 rb {{s3://amzn-s3-demo-bucket}} \
    --force
```
Output:

```
delete: s3://amzn-s3-demo-bucket/test1.txt
delete: s3://amzn-s3-demo-bucket/test2.txt
remove_bucket: amzn-s3-demo-bucket
```
For more information, see [Using high-level (s3) commands in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-s3-commands.md) in the *AWS CLI User Guide*.
+  For API details, see [Rb](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/rb.html) in *AWS CLI Command Reference*.

## restore-object

<a name="s3_RestoreObject_cli_topic"></a>

The following code example shows how to use restore-object.

AWS CLI
To create a restore request for an object
The following restore-object example restores the specified Amazon S3 Glacier object for the bucket amzn-s3-demo-bucket for 10 days.

```
aws s3api restore-object \
    --bucket {{amzn-s3-demo-bucket}} \
    --key {{doc1.rtf}} \
    --restore-request {{Days=10}}
```
This command produces no output.
For more information, see [Restoring an archived object](https://docs.aws.amazon.com/AmazonS3/latest/userguide/restoring-objects.html) in the *Amazon S3 User Guide*.
+  For API details, see [RestoreObject](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/restore-object.html) in *AWS CLI Command Reference*.

## rm

<a name="s3_Rm_cli_topic"></a>

The following code example shows how to use rm.

AWS CLI
Example 1: To delete an S3 object
The following rm example deletes a single S3 object.

```
aws s3 rm {{s3://amzn-s3-demo-bucket/test2.txt}}
```
Output:

```
delete: s3://amzn-s3-demo-bucket/test2.txt
```
Example 2: To delete all contents in a bucket
The following rm example recursively deletes all objects under a specified bucket and prefix when passed with the parameter --recursive. In this example, the bucket amzn-s3-demo-bucket contains the objects test1.txt and test2.txt.

```
aws s3 rm {{s3://amzn-s3-demo-bucket}} \
    --recursive
```
Output:

```
delete: s3://amzn-s3-demo-bucket/test1.txt
delete: s3://amzn-s3-demo-bucket/test2.txt
```
Example 3: To delete all contents in a bucket, except .jpg files
The following rm example recursively deletes all objects under a specified bucket and prefix when passed with the parameter --recursive while excluding some objects by using an --exclude parameter. In this example, the bucket amzn-s3-demo-bucket has the objects test1.txt and test2.jpg.

```
aws s3 rm {{s3://amzn-s3-demo-bucket/}} \
    --recursive \
    --exclude {{"*.jpg"}}
```
Output:

```
delete: s3://amzn-s3-demo-bucket/test1.txt
```
Example 4: To delete all contents in a bucket, except objects under the specified prefix
The following rm example recursively deletes all objects under a specified bucket and prefix when passed with the parameter --recursive while excluding all objects under a particular prefix by using an --exclude parameter. In this example, the bucket amzn-s3-demo-bucket has the objects test1.txt and another/test.txt.

```
aws s3 rm {{s3://amzn-s3-demo-bucket/}} \
    --recursive \
    --exclude {{"another/*"}}
```
Output:

```
delete: s3://amzn-s3-demo-bucket/test1.txt
```
Example 5: To delete an object from an S3 access point
The following rm example deletes a single object (mykey) from the access point (myaccesspoint).
