---
title: "Amazon Data Lifecycle Manager examples using AWS CLI: get-lifecycle-policies"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_dlm_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Data Lifecycle Manager examples using AWS CLI: get-lifecycle-policies."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-dlm-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-dlm-code-examples-3.md
---

# Amazon Data Lifecycle Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_dlm_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Data Lifecycle Manager examples using AWS CLI: get-lifecycle-policies.

## get-lifecycle-policies

<a name="dlm_GetLifecyclePolicies_cli_topic"></a>

The following code example shows how to use get-lifecycle-policies.

AWS CLI
To get a summary of your lifecycle policies
The following get-lifecycle-policies example lists all of your lifecycle policies.

```
aws dlm get-lifecycle-policies
```
Output:

```
{
    "Policies": [
        {
            "PolicyId": "policy-0123456789abcdef0",
            "Description": "My first policy",
            "State": "ENABLED"
        }
    ]
}
```
For more information, see [Automate backups with Amazon Data Lifecycle Manager](https://docs.aws.amazon.com/ebs/latest/userguide/snapshot-lifecycle.html) in the *Amazon EBS User Guide*.
+  For API details, see [GetLifecyclePolicies](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dlm/get-lifecycle-policies.html) in *AWS CLI Command Reference*.

## get-lifecycle-policy

<a name="dlm_GetLifecyclePolicy_cli_topic"></a>

The following code example shows how to use get-lifecycle-policy.

AWS CLI
To describe a lifecycle policy
The following get-lifecycle-policy example displays details for the specified lifecycle policy.

```
aws dlm get-lifecycle-policy \
    --policy-id {{policy-0123456789abcdef0}}
```
Output:

## get-lifecycle-policy (cont. 1)

```
{
    "Policy": {
        "PolicyId": "policy-0123456789abcdef0",
        "Description": "My policy",
        "State": "ENABLED",
        "ExecutionRoleArn": "arn:aws:iam::123456789012:role/AWSDataLifecycleManagerDefaultRole",
        "DateCreated": "2019-08-08T17:45:42Z",
        "DateModified": "2019-08-08T17:45:42Z",
        "PolicyDetails": {
            "PolicyType": "EBS_SNAPSHOT_MANAGEMENT",
            "ResourceTypes": [
                "VOLUME"
            ],
            "TargetTags": [
                {
                    "Key": "costCenter",
                    "Value": "115"
                }
            ],
            "Schedules": [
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
                        "Count": 5
                    }
                }
            ]
        }
    }
}
```
For more information, see [Automate backups with Amazon Data Lifecycle Manager](https://docs.aws.amazon.com/ebs/latest/userguide/snapshot-lifecycle.html) in the *Amazon EBS User Guide*.
+  For API details, see [GetLifecyclePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dlm/get-lifecycle-policy.html) in *AWS CLI Command Reference*.
