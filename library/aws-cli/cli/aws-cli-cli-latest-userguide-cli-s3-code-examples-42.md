---
title: "Amazon S3 examples using AWS CLI: rm (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 examples using AWS CLI: rm (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-41.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-43.md
---

# Amazon S3 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 examples using AWS CLI: rm (cont. 1).

## rm (cont. 1)

```
aws s3 rm {{s3://arn:aws:s3:us-west-2:123456789012:accesspoint/myaccesspoint/mykey}}
```
Output:

```
delete: s3://arn:aws:s3:us-west-2:123456789012:accesspoint/myaccesspoint/mykey
```
For more information, see [Using high-level (s3) commands in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-s3-commands.md) in the *AWS CLI User Guide*.
+  For API details, see [Rm](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/rm.html) in *AWS CLI Command Reference*.

## select-object-content

<a name="s3_SelectObjectContent_cli_topic"></a>

The following code example shows how to use select-object-content.

AWS CLI
To filter the contents of an Amazon S3 object based on an SQL statement
The following select-object-content example filters the object my-data-file.csv with the specified SQL statement and sends output to a file.

```
aws s3api select-object-content \
    --bucket {{amzn-s3-demo-bucket}} \
    --key {{my-data-file.csv}} \
    --expression {{"select * from s3object limit 100"}} \
    --expression-type '{{SQL}}' \
    --input-serialization '{{{"CSV": {}, "CompressionType": "NONE"}}}' \
    --output-serialization '{{{"CSV": {}}}}' {{"output.csv"}}
```
This command produces no output.
For more information, see [Querying data in place with Amazon S3 Select](https://docs.aws.amazon.com/AmazonS3/latest/userguide/selecting-content-from-objects.html) in the *Amazon S3 User Guide*.
+  For API details, see [SelectObjectContent](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/select-object-content.html) in *AWS CLI Command Reference*.

## sync

<a name="s3_Sync_cli_topic"></a>

The following code example shows how to use sync.

AWS CLI
Example 1: To sync all local objects to the specified bucket
The following sync example syncs objects from a local directory to the specified prefix and bucket by uploading the local files to S3. A local file will require uploading if the size of the local file is different than the size of the S3 object, the last modified time of the local file is newer than the last modified time of the S3 object, or the local file does not exist under the specified bucket and prefix. In this example, the user syncs the bucket amzn-s3-demo-bucket to the local current directory. The local current directory contains the files test.txt and test2.txt. The bucket amzn-s3-demo-bucket contains no objects.

```
aws s3 sync {{.}} {{s3://amzn-s3-demo-bucket}}
```
Output:

```
upload: test.txt to s3://amzn-s3-demo-bucket/test.txt
upload: test2.txt to s3://amzn-s3-demo-bucket/test2.txt
```
Example 2: To sync all S3 objects from the specified S3 bucket to another bucket
The following sync example syncs objects under a specified prefix and bucket to objects under another specified prefix and bucket by copying S3 objects. An S3 object will require copying if the sizes of the two S3 objects differ, the last modified time of the source is newer than the last modified time of the destination, or the S3 object does not exist under the specified bucket and prefix destination.
In this example, the user syncs the bucket amzn-s3-demo-bucket to the bucket amzn-s3-demo-bucket2. The bucket amzn-s3-demo-bucket contains the objects test.txt and test2.txt. The bucket amzn-s3-demo-bucket2 contains no objects.

```
aws s3 sync {{s3://amzn-s3-demo-bucket}} {{s3://amzn-s3-demo-bucket2}}
```
Output:
