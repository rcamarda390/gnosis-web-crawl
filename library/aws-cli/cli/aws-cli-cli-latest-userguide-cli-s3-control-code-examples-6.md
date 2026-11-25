---
title: "Amazon S3 Control examples using AWS CLI: put-public-access-block"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3-control_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 Control examples using AWS CLI: put-public-access-block."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-control-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-control-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-control-code-examples-7.md
---

# Amazon S3 Control examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3-control_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 Control examples using AWS CLI: put-public-access-block.

## put-public-access-block

<a name="s3-control_PutPublicAccessBlock_cli_topic"></a>

The following code example shows how to use put-public-access-block.

AWS CLI
To edit block public access settings for an account
The following put-public-access-block example toggles all block public access settings to true for the specified account.

```
aws s3control put-public-access-block \
    --account-id {{123456789012}} \
    --public-access-block-configuration '{{{"BlockPublicAcls": true, "IgnorePublicAcls": true, "BlockPublicPolicy": true, "RestrictPublicBuckets": true}}}'
```
This command produces no output.
For more information, see [Configuring block public access settings for your account](https://docs.aws.amazon.com/AmazonS3/latest/userguide/configuring-block-public-access-account.html) in the *Amazon S3 User Guide*.
+  For API details, see [PutPublicAccessBlock](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3control/put-public-access-block.html) in *AWS CLI Command Reference*.

## submit-multi-region-access-point-routes

<a name="s3-control_SubmitMultiRegionAccessPointRoutes_cli_topic"></a>

The following code example shows how to use submit-multi-region-access-point-routes.

AWS CLI
To update your Multi-Region Access Point routing configuration
The following submit-multi-region-access-point-routes example updates the routing statuses of amzn-s3-demo-bucket1 and amzn-s3-demo-bucket2 in the us-west-2 Region for your Multi-Region Access Point.

```
aws s3control submit-multi-region-access-point-routes \
    --region {{us-west-2}} \
    --account-id {{123456789012}} \
    --mrap {{MultiRegionAccessPoint_ARN}} \
    --route-updates {{Bucket=amzn-s3-demo-bucket1,TrafficDialPercentage=100}} {{Bucket=amzn-s3-demo-bucket2,TrafficDialPercentage=0}}
```
This command produces no output.
For more information, see [Using Amazon S3 Multi-Region Access Point failover controls](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingFailover.html) in the *Amazon S3 User Guide*.
+  For API details, see [SubmitMultiRegionAccessPointRoutes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3control/submit-multi-region-access-point-routes.html) in *AWS CLI Command Reference*.

## update-job-priority

<a name="s3-control_UpdateJobPriority_cli_topic"></a>

The following code example shows how to use update-job-priority.

AWS CLI
To update the job priority of an Amazon S3 batch operations job
The following update-job-priority example updates the specified job to a new priority.

```
aws s3control update-job-priority \
    --account-id {{123456789012}} \
    --job-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --priority {{52}}
```
Output:

```
{
    "JobId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "Priority": 52
}
```
For more information, see [Assigning job priority](https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-job-priority.html) in the *Amazon S3 User Guide*.
+  For API details, see [UpdateJobPriority](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3control/update-job-priority.html) in *AWS CLI Command Reference*.
