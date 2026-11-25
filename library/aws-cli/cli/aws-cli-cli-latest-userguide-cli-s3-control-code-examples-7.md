---
title: "Amazon S3 Control examples using AWS CLI: update-job-status"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3-control_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 Control examples using AWS CLI: update-job-status."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-control-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-control-code-examples-6.md
---

# Amazon S3 Control examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3-control_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 Control examples using AWS CLI: update-job-status.

## update-job-status

<a name="s3-control_UpdateJobStatus_cli_topic"></a>

The following code example shows how to use update-job-status.

AWS CLI
To update the status of an Amazon S3 batch operations job
The following update-job-status example cancels the specified job which is awaiting approval.

```
aws s3control update-job-status \
    --account-id {{123456789012}} \
    --job-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --requested-job-status {{Cancelled}}
```
Output:

```
{
    "Status": "Cancelled",
    "JobId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
The following update-job-status example confirms and runs the specified which is awaiting approval.

```
aws s3control update-job-status \
    --account-id {{123456789012}} \
    --job-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}} \
    --requested-job-status {{Ready}}
```
Output:

```
{
    "Status": "Ready",
    "JobId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
}
```
The following update-job-status example cancels the specified job which is running.

```
aws s3control update-job-status \
    --account-id {{123456789012}} \
    --job-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}} \
    --requested-job-status {{Cancelled}}
```
Output:

```
{
    "Status": "Cancelling",
    "JobId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
}
```
For more information, see [Tracking job status and completion reports](https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-job-status.html) in the *Amazon S3 User Guide*.
+  For API details, see [UpdateJobStatus](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3control/update-job-status.html) in *AWS CLI Command Reference*.
