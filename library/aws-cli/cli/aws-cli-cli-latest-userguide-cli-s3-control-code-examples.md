---
title: "Amazon S3 Control examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3-control_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 Control examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-control-code-examples-2.md
---

# Amazon S3 Control examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3-control_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 Control examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Amazon S3 Control.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## create-access-point

<a name="s3-control_CreateAccessPoint_cli_topic"></a>

The following code example shows how to use create-access-point.

AWS CLI
To create an access point
The following create-access-point example creates an access point named finance-ap for the bucket amzn-s3-demo-bucket in account 123456789012. Before running this example, replace the access point name, bucket name, and account number with appropriate values for your use case.

```
aws s3control create-access-point \
    --account-id {{123456789012}} \
    --bucket {{amzn-s3-demo-bucket}} \
    --name {{finance-ap}}
```
This command produces no output.
For more information, see [Creating Access Points](https://docs.aws.amazon.com/AmazonS3/latest/dev/creating-access-points.html) in the *Amazon Simple Storage Service Developer Guide*.
+  For API details, see [CreateAccessPoint](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3control/create-access-point.html) in *AWS CLI Command Reference*.

## create-job

<a name="s3-control_CreateJob_cli_topic"></a>

The following code example shows how to use create-job.

AWS CLI
To create an Amazon S3 batch operations job
The following create-job example creates an Amazon S3 batch operations job to tag objects as confidential in the bucket employee-records.

```
aws s3control create-job \
    --account-id {{123456789012}} \
    --operation '{{{"S3PutObjectTagging": { "TagSet": [{"Key":"confidential", "Value":"true"}] }}}}' \
    --report '{{{"Bucket":"arn:aws:s3:::amzn-s3-demo-bucket2","Prefix":"batch-op-create-job", "Format":"Report_CSV_20180820","Enabled":true,"ReportScope":"AllTasks"}}}' \
    --manifest '{{{"Spec":{"Format":"S3BatchOperations_CSV_20180820","Fields":["Bucket","Key"]},"Location":{"ObjectArn":"arn:aws:s3:::amzn-s3-demo-bucket2/inv-report/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222.csv","ETag":"69f52a4e9f797e987155d9c8f5880897"}}}}' \
    --priority {{42}} \
    --role-arn {{arn:aws:iam::123456789012:role/S3BatchJobRole}}
```
Output:

```
{
    "JobId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Creating an S3 Batch Operations job](https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-create-job.html) in the *Amazon S3 User Guide*.
+  For API details, see [CreateJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3control/create-job.html) in *AWS CLI Command Reference*.

## delete-access-point-policy

<a name="s3-control_DeleteAccessPointPolicy_cli_topic"></a>

The following code example shows how to use delete-access-point-policy.

AWS CLI
To delete an access point policy
The following delete-access-point-policy example deletes the access point policy from the access point named finance-ap in account 123456789012. Before running this example, replace the access point name and account number with appropriate values for your use case.

```
aws s3control delete-access-point-policy \
    --account-id {{123456789012}} \
    --name {{finance-ap}}
```
This command produces no output.
For more information, see [Managing Data Access with Amazon S3 Access Points](https://docs.aws.amazon.com/AmazonS3/latest/dev/access-points.html) in the *Amazon Simple Storage Service Developer Guide*.
+  For API details, see [DeleteAccessPointPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3control/delete-access-point-policy.html) in *AWS CLI Command Reference*.
