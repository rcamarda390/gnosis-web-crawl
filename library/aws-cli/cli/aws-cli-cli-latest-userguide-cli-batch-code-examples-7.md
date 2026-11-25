---
title: "AWS Batch examples using AWS CLI: update-job-queue"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_batch_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Batch examples using AWS CLI: update-job-queue."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-batch-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-batch-code-examples-6.md
---

# AWS Batch examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_batch_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Batch examples using AWS CLI: update-job-queue.

## update-job-queue

<a name="batch_UpdateJobQueue_cli_topic"></a>

The following code example shows how to use update-job-queue.

AWS CLI
To update a job queue
The following update-job-queue example disables a job queue so that it can be deleted.

```
aws batch update-job-queue \
    --job-queue {{GPGPU}} \
    --state {{DISABLED}}
```
Output:

```
{
    "jobQueueArn": "arn:aws:batch:us-west-2:123456789012:job-queue/GPGPU",
    "jobQueueName": "GPGPU"
}
```
For more information, see [Delete a job queue in AWS Batch](https://docs.aws.amazon.com/batch/latest/userguide/delete-job-queue.html) in the *AWS Batch User Guide*.
+  For API details, see [UpdateJobQueue](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/batch/update-job-queue.html) in *AWS CLI Command Reference*.
