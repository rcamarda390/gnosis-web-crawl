---
title: "AWS Batch examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_batch_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Batch examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-batch-code-examples-2.md
---

# AWS Batch examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_batch_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Batch examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with AWS Batch.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## cancel-job

<a name="batch_CancelJob_cli_topic"></a>

The following code example shows how to use cancel-job.

AWS CLI
To cancel a job
The following cancel-job example cancels a job with the specified job ID.

```
aws batch cancel-job \
    --job-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --reason {{"Cancelling job."}}
```
This command produces no output.
For more information, see [Job states](https://docs.aws.amazon.com/batch/latest/userguide/job_states.html) in the *AWS Batch User Guide*.
+  For API details, see [CancelJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/batch/cancel-job.html) in *AWS CLI Command Reference*.

## create-compute-environment

<a name="batch_CreateComputeEnvironment_cli_topic"></a>

The following code example shows how to use create-compute-environment.

AWS CLI
Example 1: To create a managed compute environment with On-Demand instances
The following create-compute-environment example creates a managed compute environment with specific C4 instance types that are launched on demand. The compute environment is called C4OnDemand.

```
aws batch create-compute-environment \
    --cli-input-json {{file://<path_to_json_file>/C4OnDemand.json}}
```
Contents of C4OnDemand.json:

```
{
    "computeEnvironmentName": "C4OnDemand",
    "type": "MANAGED",
    "state": "ENABLED",
    "computeResources": {
        "type": "EC2",
        "minvCpus": 0,
        "maxvCpus": 128,
        "desiredvCpus": 48,
        "instanceTypes": [
            "c4.large",
            "c4.xlarge",
            "c4.2xlarge",
            "c4.4xlarge",
            "c4.8xlarge"
        ],
        "subnets": [
            "subnet-220c0e0a",
            "subnet-1a95556d",
            "subnet-978f6dce"
        ],
        "securityGroupIds": [
            "sg-cf5093b2"
        ],
        "ec2KeyPair": "id_rsa",
        "instanceRole": "ecsInstanceRole",
        "tags": {
            "Name": "Batch Instance - C4OnDemand"
        }
    },
    "serviceRole": "arn:aws:iam::123456789012:role/AWSBatchServiceRole"
}
```
Output:
