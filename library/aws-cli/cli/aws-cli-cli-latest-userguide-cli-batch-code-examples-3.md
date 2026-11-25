---
title: "AWS Batch examples using AWS CLI: create-job-queue (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_batch_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Batch examples using AWS CLI: create-job-queue (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-batch-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-batch-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-batch-code-examples-4.md
---

# AWS Batch examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_batch_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Batch examples using AWS CLI: create-job-queue (cont. 1).

## create-job-queue (cont. 1)

```
{
    "jobQueueArn": "arn:aws:batch:us-west-2:123456789012:job-queue/HighPriority",
    "jobQueueName": "HighPriority"
}
```
For more information, see [Create a job queue](https://docs.aws.amazon.com/batch/latest/userguide/create-job-queue.html) in the *AWS Batch User Guide*.
+  For API details, see [CreateJobQueue](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/batch/create-job-queue.html) in *AWS CLI Command Reference*.

## delete-compute-environment

<a name="batch_DeleteComputeEnvironment_cli_topic"></a>

The following code example shows how to use delete-compute-environment.

AWS CLI
To delete a compute environment
The following delete-compute-environment example deletes the P2OnDemand compute environment.

```
aws batch delete-compute-environment \
    --compute-environment {{P2OnDemand}}
```
This command produces no output.
For more information, see [Compute environments for AWS Batch](https://docs.aws.amazon.com/batch/latest/userguide/compute_environments.html) in the *AWS Batch User Guide*.
+  For API details, see [DeleteComputeEnvironment](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/batch/delete-compute-environment.html) in *AWS CLI Command Reference*.

## delete-job-queue

<a name="batch_DeleteJobQueue_cli_topic"></a>

The following code example shows how to use delete-job-queue.

AWS CLI
To delete a job queue
The following delete-job-queue example deletes the GPGPU job queue.

```
aws batch delete-job-queue \
    --job-queue {{GPGPU}}
```
This command produces no output.
For more information, see [Delete a job queue in AWS Batch](https://docs.aws.amazon.com/batch/latest/userguide/delete-job-queue.html) in the *AWS Batch User Guide*.
+  For API details, see [DeleteJobQueue](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/batch/delete-job-queue.html) in *AWS CLI Command Reference*.

## deregister-job-definition

<a name="batch_DeregisterJobDefinition_cli_topic"></a>

The following code example shows how to use deregister-job-definition.

AWS CLI
To deregister a job definition
The following deregister-job-definition example deregisters a job definition called sleep10.

```
aws batch deregister-job-definition \
    --job-definition {{sleep10}}
```
This command produces no output.
For more information, see [Job definitions](https://docs.aws.amazon.com/batch/latest/userguide/job_definitions.html) in the *AWS Batch User Guide*.
+  For API details, see [DeregisterJobDefinition](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/batch/deregister-job-definition.html) in *AWS CLI Command Reference*.

## describe-compute-environments

<a name="batch_DescribeComputeEnvironments_cli_topic"></a>

The following code example shows how to use describe-compute-environments.

AWS CLI
To describe a compute environment
The following describe-compute-environments example describes the P2OnDemand compute environment.

```
aws batch describe-compute-environments \
    --compute-environments {{P2OnDemand}}
```
Output:
