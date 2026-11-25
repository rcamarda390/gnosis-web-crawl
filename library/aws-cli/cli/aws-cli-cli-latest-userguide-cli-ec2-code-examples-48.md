---
title: "Amazon EC2 examples using AWS CLI: create-replace-root-volume-task"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: create-replace-root-volume-task."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-47.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-49.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: create-replace-root-volume-task.

## create-replace-root-volume-task

<a name="ec2_CreateReplaceRootVolumeTask_cli_topic"></a>

The following code example shows how to use create-replace-root-volume-task.

AWS CLI
Example 1: To restore a root volume to its initial launch state
The following create-replace-root-volume-task example restores the root volume of instance i-0123456789abcdefa to its initial launch state.

```
aws ec2 create-replace-root-volume-task \
    --instance-id {{i-0123456789abcdefa}}
```
Output:

```
{
    "ReplaceRootVolumeTask":
    {
        "InstanceId": "i-0123456789abcdefa",
        "ReplaceRootVolumeTaskId": "replacevol-0111122223333abcd",
        "TaskState": "pending",
        "StartTime": "2022-03-14T15:06:38Z",
        "Tags": []
    }
}
```
Example 2: To restore a root volume to a specific snapshot
The following create-replace-root-volume-task example restores the root volume of instance i-0123456789abcdefa to snapshot snap-0abcdef1234567890.

```
aws ec2 create-replace-root-volume-task \
    --instance-id {{i-0123456789abcdefa}} \
    --snapshot-id  {{snap-0abcdef1234567890}}
```
Output:

```
{
    "ReplaceRootVolumeTask":
    {
        "InstanceId": "i-0123456789abcdefa",
        "ReplaceRootVolumeTaskId": "replacevol-0555566667777abcd",
        "TaskState": "pending",
        "StartTime": "2022-03-14T15:16:28Z",
        "Tags": []
    }
}
```
For more information, see [Replace a root volume](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/replace-root.html) in the *Amazon EC2 User Guide*.
+  For API details, see [CreateReplaceRootVolumeTask](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-replace-root-volume-task.html) in *AWS CLI Command Reference*.

## create-reserved-instances-listing

<a name="ec2_CreateReservedInstancesListing_cli_topic"></a>

The following code example shows how to use create-reserved-instances-listing.

AWS CLI
To list a Reserved Instance in the Reserved Instance Marketplace
The following create-reserved-instances-listing example creates a listing for the specified Reserved Instance in the Reserved Instance Marketplace.

```
aws ec2 create-reserved-instances-listing \
    --reserved-instances-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --instance-count {{3}} \
    --price-schedules {{CurrencyCode=USD,Price=25.50}} \
    --client-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:

## create-reserved-instances-listing (cont. 1)

```
{
    "ReservedInstancesListings": [
        {
            "ClientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "CreateDate": "2024-05-14T18:12:30.000Z",
            "InstanceCounts": [
                {
                    "InstanceCount": 3,
                    "State": "available"
                },
                {
                    "InstanceCount": 0,
                    "State": "sold"
                },
                {
                    "InstanceCount": 0,
                    "State": "cancelled"
                },
                {
                    "InstanceCount": 0,
                    "State": "pending"
                }
            ],
            "PriceSchedules": [
                {
                    "Active": true,
                    "CurrencyCode": "USD",
                    "Price": 25.5,
                    "Term": 11
                }
            ],
            "ReservedInstancesId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "ReservedInstancesListingId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "Status": "active",
            "StatusMessage": "active",
            "Tags": [],
            "UpdateDate": "2024-05-14T18:12:30.000Z"
        }
    ]
}
```
For more information, see [Sell Reserved Instances for Amazon EC2 in the Reserved Instance Marketplace](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ri-market-general.html) in the *Amazon EC2 User Guide*.
+  For API details, see [CreateReservedInstancesListing](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-reserved-instances-listing.html) in *AWS CLI Command Reference*.
