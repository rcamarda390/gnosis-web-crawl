---
title: "Amazon S3 Control examples using AWS CLI: delete-access-point"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3-control_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 Control examples using AWS CLI: delete-access-point."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-control-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-control-code-examples-3.md
---

# Amazon S3 Control examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3-control_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 Control examples using AWS CLI: delete-access-point.

## delete-access-point

<a name="s3-control_DeleteAccessPoint_cli_topic"></a>

The following code example shows how to use delete-access-point.

AWS CLI
To delete an access point
The following delete-access-point example deletes an access point named finance-ap in account 123456789012. Before running this example, replace the access point name and account number with appropriate values for your use case.

```
aws s3control delete-access-point \
    --account-id {{123456789012}} \
    --name {{finance-ap}}
```
This command produces no output.
For more information, see [Managing Data Access with Amazon S3 Access Points](https://docs.aws.amazon.com/AmazonS3/latest/dev/access-points.html) in the *Amazon Simple Storage Service Developer Guide*.
+  For API details, see [DeleteAccessPoint](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3control/delete-access-point.html) in *AWS CLI Command Reference*.

## delete-public-access-block

<a name="s3-control_DeletePublicAccessBlock_cli_topic"></a>

The following code example shows how to use delete-public-access-block.

AWS CLI
To delete block public access settings for an account
The following delete-public-access-block example deletes block public access settings for the specified account.

```
aws s3control delete-public-access-block \
    --account-id {{123456789012}}
```
This command produces no output.
For more information, see [Configuring block public access settings for your account](https://docs.aws.amazon.com/AmazonS3/latest/userguide/configuring-block-public-access-account.html) in the *Amazon S3 User Guide*.
+  For API details, see [DeletePublicAccessBlock](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3control/delete-public-access-block.html) in *AWS CLI Command Reference*.

## describe-job

<a name="s3-control_DescribeJob_cli_topic"></a>

The following code example shows how to use describe-job.

AWS CLI
To describe an Amazon S3 batch operations job
The following describe-job example provides configuration parameters and status for the specified batch operations job.

```
aws s3control describe-job \
    --account-id {{123456789012}} \
    --job-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

## describe-job (cont. 1)

```
{
    "Job": {
        "TerminationDate": "2019-10-03T21:49:53.944Z",
        "JobId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "FailureReasons": [],
        "Manifest": {
            "Spec": {
                "Fields": [
                    "Bucket",
                    "Key"
                ],
                "Format": "S3BatchOperations_CSV_20180820"
            },
            "Location": {
                "ETag": "69f52a4e9f797e987155d9c8f5880897",
                "ObjectArn": "arn:aws:s3:::amzn-s3-demo-bucket/inv-report/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222.csv"
            }
        },
        "Operation": {
            "S3PutObjectTagging": {
                "TagSet": [
                    {
                        "Value": "true",
                        "Key": "confidential"
                    }
                ]
            }
        },
        "RoleArn": "arn:aws:iam::123456789012:role/S3BatchJobRole",
        "ProgressSummary": {
            "TotalNumberOfTasks": 8,
            "NumberOfTasksFailed": 0,
            "NumberOfTasksSucceeded": 8
        },
        "Priority": 42,
        "Report": {
            "ReportScope": "AllTasks",
            "Format": "Report_CSV_20180820",
            "Enabled": true,
            "Prefix": "batch-op-create-job",
            "Bucket": "arn:aws:s3:::amzn-s3-demo-bucket"
        },
        "JobArn": "arn:aws:s3:us-west-2:123456789012:job/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "CreationTime": "2019-10-03T21:48:48.048Z",
        "Status": "Complete"
    }
}
```
For more information, see [Tracking job status and completion reports](https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-job-status.html) in the *Amazon S3 User Guide*.
+  For API details, see [DescribeJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3control/describe-job.html) in *AWS CLI Command Reference*.
