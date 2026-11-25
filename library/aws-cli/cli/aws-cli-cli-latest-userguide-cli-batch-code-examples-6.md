---
title: "AWS Batch examples using AWS CLI: register-job-definition"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_batch_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Batch examples using AWS CLI: register-job-definition."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-batch-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-batch-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-batch-code-examples-7.md
---

# AWS Batch examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_batch_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Batch examples using AWS CLI: register-job-definition.

## register-job-definition

<a name="batch_RegisterJobDefinition_cli_topic"></a>

The following code example shows how to use register-job-definition.

AWS CLI
To register a job definition
The following register-job-definition example registers a job definition for a simple container job.

```
aws batch register-job-definition \
    --job-definition-name {{sleep30}} \
    --type {{container}} \
    --container-properties '{{{ "image": "busybox", "vcpus": 1, "memory": 128, "command": [ "sleep", "30"]}}}'
```
Output:

```
{
    "jobDefinitionArn": "arn:aws:batch:us-west-2:123456789012:job-definition/sleep30:1",
    "jobDefinitionName": "sleep30",
    "revision": 1
}
```
For more information, see [Create a single-node job definition](https://docs.aws.amazon.com/batch/latest/userguide/create-job-definition.html) in the *AWS Batch User Guide*.
+  For API details, see [RegisterJobDefinition](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/batch/register-job-definition.html) in *AWS CLI Command Reference*.

## submit-job

<a name="batch_SubmitJob_cli_topic"></a>

The following code example shows how to use submit-job.

AWS CLI
To submit a job
The following submit-job example submits a simple container job called example to the HighPriority job queue.

```
aws batch submit-job \
    --job-name {{example}} \
    --job-queue {{HighPriority}} \
    --job-definition {{sleep60}}
```
Output:

```
{
    "jobName": "example",
    "jobId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Tutorial: submit a job](https://docs.aws.amazon.com/batch/latest/userguide/submit_job.html) in the *AWS Batch User Guide*.
+  For API details, see [SubmitJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/batch/submit-job.html) in *AWS CLI Command Reference*.

## terminate-job

<a name="batch_TerminateJob_cli_topic"></a>

The following code example shows how to use terminate-job.

AWS CLI
To terminate a job
The following terminate-job example terminates a job with the specified job ID.

```
aws batch terminate-job \
    --job-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --reason {{"Terminating job."}}
```
This command produces no output.
For more information, see [Job states](https://docs.aws.amazon.com/batch/latest/userguide/job_states.html) in the *AWS Batch User Guide*.
+  For API details, see [TerminateJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/batch/terminate-job.html) in *AWS CLI Command Reference*.

## update-compute-environment

<a name="batch_UpdateComputeEnvironment_cli_topic"></a>

The following code example shows how to use update-compute-environment.

AWS CLI
To update a compute environment
The following update-compute-environment example disables the P2OnDemand compute environment so it can be deleted.

```
aws batch update-compute-environment \
    --compute-environment {{P2OnDemand}} \
    --state {{DISABLED}}
```
Output:

```
{
    "computeEnvironmentName": "P2OnDemand",
    "computeEnvironmentArn": "arn:aws:batch:us-west-2:123456789012:compute-environment/P2OnDemand"
}
```
For more information, see [Update a compute environment in AWS Batch](https://docs.aws.amazon.com/batch/latest/userguide/updating-compute-environments.html) in the *AWS Batch User Guide*.
+  For API details, see [UpdateComputeEnvironment](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/batch/update-compute-environment.html) in *AWS CLI Command Reference*.
