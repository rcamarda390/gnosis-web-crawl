---
title: "AWS Batch examples using AWS CLI: create-compute-environment (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_batch_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Batch examples using AWS CLI: create-compute-environment (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-batch-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-batch-code-examples-3.md
---

# AWS Batch examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_batch_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Batch examples using AWS CLI: create-compute-environment (cont. 1).

## create-compute-environment (cont. 1)

```
{
    "computeEnvironmentName": "C4OnDemand",
    "computeEnvironmentArn": "arn:aws:batch:us-west-2:123456789012:compute-environment/C4OnDemand"
}
```
For more information, see [Create a compute environment](https://docs.aws.amazon.com/batch/latest/userguide/create-compute-environment.html) in the *AWS Batch User Guide*.
Example 2: To create a managed compute environment with Spot Instances
The following create-compute-environment example creates a managed compute environment with the M4 instance type that is launched when the Spot bid price is at or below 20% of the On-Demand price for the instance type. The compute environment is called M4Spot.

```
aws batch create-compute-environment \
    --cli-input-json {{file://<path_to_json_file>/M4Spot.json}}
```
Contents of M4Spot.json:

```
{
    "computeEnvironmentName": "M4Spot",
    "type": "MANAGED",
    "state": "ENABLED",
    "computeResources": {
        "type": "SPOT",
        "spotIamFleetRole": "arn:aws:iam::123456789012:role/aws-ec2-spot-fleet-role",
        "minvCpus": 0,
        "maxvCpus": 128,
        "desiredvCpus": 4,
        "instanceTypes": [
            "m4"
        ],
        "bidPercentage": 20,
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
            "Name": "Batch Instance - M4Spot"
        }
    },
    "serviceRole": "arn:aws:iam::123456789012:role/AWSBatchServiceRole"
}
```
Output:

## create-compute-environment (cont. 2)

```
{
    "computeEnvironmentName": "M4Spot",
    "computeEnvironmentArn": "arn:aws:batch:us-west-2:123456789012:compute-environment/M4Spot"
}
```
For more information, see [Create a compute environment](https://docs.aws.amazon.com/batch/latest/userguide/create-compute-environment.html) in the *AWS Batch User Guide*.
+  For API details, see [CreateComputeEnvironment](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/batch/create-compute-environment.html) in *AWS CLI Command Reference*.

## create-job-queue

<a name="batch_CreateJobQueue_cli_topic"></a>

The following code example shows how to use create-job-queue.

AWS CLI
Example 1: To create a low priority job queue with a single compute environment
The following create-job-queue example creates a job queue called LowPriority that uses the M4Spot compute environment.

```
aws batch create-job-queue \
    --cli-input-json {{file://<path_to_json_file>/LowPriority.json}}
```
Contents of LowPriority.json:

```
{
    "jobQueueName": "LowPriority",
    "state": "ENABLED",
    "priority": 10,
    "computeEnvironmentOrder": [
        {
            "order": 1,
            "computeEnvironment": "M4Spot"
        }
    ]
}
```
Output:

```
{
    "jobQueueArn": "arn:aws:batch:us-west-2:123456789012:job-queue/LowPriority",
    "jobQueueName": "LowPriority"
}
```
For more information, see [Create a job queue](https://docs.aws.amazon.com/batch/latest/userguide/create-job-queue.html) in the *AWS Batch User Guide*.
Example 2: To create a high priority job queue with two compute environments
The following create-job-queue example creates a job queue called HighPriority that uses the C4OnDemand compute environment with an order of 1 and the M4Spot compute environment with an order of 2. The scheduler will attempt to place jobs on the C4OnDemand compute environment first.

```
aws batch create-job-queue \
    --cli-input-json {{file://<path_to_json_file>/HighPriority.json}}
```
Contents of HighPriority.json:

```
{
    "jobQueueName": "HighPriority",
    "state": "ENABLED",
    "priority": 1,
    "computeEnvironmentOrder": [
        {
            "order": 1,
            "computeEnvironment": "C4OnDemand"
        },
        {
            "order": 2,
            "computeEnvironment": "M4Spot"
        }
    ]
}
```
Output:
