---
title: "Scripting example for the Amazon S3 bucket lifecycle in the AWS CLI: Files"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-s3-lifecycle-example.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Scripting example for the Amazon S3 bucket lifecycle in the AWS CLI: Files."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-s3-lifecycle-example.md
---

# Scripting example for the Amazon S3 bucket lifecycle in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-s3-lifecycle-example.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Scripting example for the Amazon S3 bucket lifecycle in the AWS CLI: Files.

## Files

<a name="cli-services-s3-lifecycle-example-files"></a>

The example contains the following files:

bucket-operations.sh
This main script file can be sourced from another file. It includes functions that perform the following tasks:
+ Creating a bucket and verifying that it exists
+ Copying a file from the local computer to a bucket
+ Copying a file from one bucket location to a different bucket location
+ Listing the contents of a bucket
+ Deleting a file from a bucket
+ Deleting a bucket
View the code for [bucket-operations.sh](https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/aws-cli/bash-linux/s3/bucket-lifecycle-operations/bucket_operations.sh) on *GitHub*.

test-bucket-operations.sh
The shell script file test-bucket-operations.sh demonstrates how to call the functions by sourcing the bucket-operations.sh file and calling each of the functions. After calling functions, the test script removes all resources that it created.
View the code for [test-bucket-operations.sh](https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/aws-cli/bash-linux/s3/bucket-lifecycle-operations/test_bucket_operations.sh) on *GitHub*.

awsdocs-general.sh
The script file awsdocs-general.sh holds general purpose functions used across advanced code examples for the AWS CLI.
View the code for [awsdocs-general.sh](https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/aws-cli/bash-linux/s3/bucket-lifecycle-operations/awsdocs_general.sh) on *GitHub*.

## References

<a name="cli-services-s3-lifecycle-example-references"></a>

AWS CLI reference:
+ [aws s3api](https://docs.aws.amazon.com/cli/latest/reference/s3api/index.html)
+ [aws s3api create-bucket](https://docs.aws.amazon.com/cli/latest/reference/s3api/create-bucket.html)
+ [aws s3api copy-object](https://docs.aws.amazon.com/cli/latest/reference/s3api/copy-object.html)
+ [aws s3api delete-bucket](https://docs.aws.amazon.com/cli/latest/reference/s3api/delete-bucket.html)
+ [aws s3api delete-object](https://docs.aws.amazon.com/cli/latest/reference/s3api/delete-object.html)
+ [aws s3api head-bucket](https://docs.aws.amazon.com/cli/latest/reference/s3api/head-bucket.html)
+ [aws s3api list-objects](https://docs.aws.amazon.com/cli/latest/reference/s3api/list-objects.html)
+ [aws s3api put-object](https://docs.aws.amazon.com/cli/latest/reference/s3api/put-object.html)

Other reference:
+ [Working with Amazon S3 buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingBucket.html) in the *Amazon S3 User Guide*
+ [Working with Amazon S3 objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingObjects.html) in the *Amazon S3 User Guide*
+ To view and contribute to AWS SDK and AWS CLI code examples, see the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/) on *GitHub*.
