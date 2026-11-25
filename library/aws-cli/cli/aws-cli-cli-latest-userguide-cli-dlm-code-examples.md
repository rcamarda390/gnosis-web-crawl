---
title: "Amazon Data Lifecycle Manager examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_dlm_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Data Lifecycle Manager examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-dlm-code-examples-2.md
---

# Amazon Data Lifecycle Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_dlm_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Data Lifecycle Manager examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Amazon Data Lifecycle Manager.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## create-default-role

<a name="dlm_CreateDefaultRole_cli_topic"></a>

The following code example shows how to use create-default-role.

AWS CLI
To create the required IAM role for Amazon DLM
The following create-default-role example creates the AWSDataLifecycleManagerDefaultRole default role for managing snapshots.

```
aws dlm create-default-role \
    --resource-type {{snapshot}}
```
This command produces no output.
For more information, see [Default service roles for Amazon Data Lifecycle Manager](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/service-role.html#default-service-roles) in the *Amazon Elastic Compute Cloud User Guide*.
+  For API details, see [CreateDefaultRole](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dlm/create-default-role.html) in *AWS CLI Command Reference*.

## create-lifecycle-policy

<a name="dlm_CreateLifecyclePolicy_cli_topic"></a>

The following code example shows how to use create-lifecycle-policy.

AWS CLI
To create a lifecycle policy
The following create-lifecycle-policy example creates a lifecycle policy that creates a daily snapshot of volumes at the specified time. The specified tags are added to the snapshots, and tags are also copied from the volume and added to the snapshots. If creating a new snapshot exceeds the specified maximum count, the oldest snapshot is deleted.

```
aws dlm create-lifecycle-policy \
    --description {{"My first policy"}} \
    --state {{ENABLED}} \
    --execution-role-arn {{arn:aws:iam::12345678910:role/AWSDataLifecycleManagerDefaultRole}} \
    --policy-details {{file://policyDetails.json}}
```
Contents of policyDetails.json:

```
{
    "ResourceTypes": [
        "VOLUME"
    ],
    "TargetTags": [
        {
            "Key": "costCenter",
            "Value": "115"
        }
    ],
    "Schedules":[
        {
            "Name": "DailySnapshots",
            "CopyTags": true,
            "TagsToAdd": [
                {
                    "Key": "type",
                    "Value": "myDailySnapshot"
                }
            ],
            "CreateRule": {
                "Interval": 24,
                "IntervalUnit": "HOURS",
                "Times": [
                    "03:00"
                ]
            },
            "RetainRule": {
                "Count":5
            }
        }
    ]
}
```
Output:

```
{
    "PolicyId": "policy-0123456789abcdef0"
}
```
For more information, see [Create Amazon Data Lifecycle Manager custom policy for EBS snapshots](https://docs.aws.amazon.com/ebs/latest/userguide/snapshot-ami-policy.html) in the *Amazon EBS User Guide*.
+  For API details, see [CreateLifecyclePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dlm/create-lifecycle-policy.html) in *AWS CLI Command Reference*.

## delete-lifecycle-policy

<a name="dlm_DeleteLifecyclePolicy_cli_topic"></a>

The following code example shows how to use delete-lifecycle-policy.

AWS CLI
To delete a lifecycle policy
The following delete-lifecycle-policy example deletes the specified lifecycle policy.

```
aws dlm delete-lifecycle-policy \
    --policy-id {{policy-0123456789abcdef0}}
```
This command produces no output.
For more information, see [Delete Amazon Data Lifecycle Manager policies](https://docs.aws.amazon.com/ebs/latest/userguide/delete.html) in the *Amazon EBS User Guide*.
+  For API details, see [DeleteLifecyclePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dlm/delete-lifecycle-policy.html) in *AWS CLI Command Reference*.
