---
title: "Amazon EC2 examples using AWS CLI: describe-snapshot-tier-status"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: describe-snapshot-tier-status."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-180.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-182.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: describe-snapshot-tier-status.

## describe-snapshot-tier-status

<a name="ec2_DescribeSnapshotTierStatus_cli_topic"></a>

The following code example shows how to use describe-snapshot-tier-status.

AWS CLI
To view archival information about an archived snapshot
The following describe-snapshot-tier-status example provides archival information about an archived snapshot.

```
aws ec2 describe-snapshot-tier-status \
    --filters {{"Name=snapshot-id, Values=snap-01234567890abcedf"}}
```
Output:

```
{
    "SnapshotTierStatuses": [
        {
            "Status": "completed",
            "ArchivalCompleteTime": "2021-09-15T17:33:16.147Z",
            "LastTieringProgress": 100,
            "Tags": [],
            "VolumeId": "vol-01234567890abcedf",
            "LastTieringOperationStatus": "archival-completed",
            "StorageTier": "archive",
            "OwnerId": "123456789012",
            "SnapshotId": "snap-01234567890abcedf",
            "LastTieringStartTime": "2021-09-15T16:44:37.574Z"
        }
    ]
}
```
For more information, see [View archived Amazon EBS snapshots](https://docs.aws.amazon.com/ebs/latest/userguide/view-archived-snapshot.html) in the *Amazon EBS User Guide*.
+  For API details, see [DescribeSnapshotTierStatus](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-snapshot-tier-status.html) in *AWS CLI Command Reference*.

## describe-snapshots

<a name="ec2_DescribeSnapshots_cli_topic"></a>

The following code example shows how to use describe-snapshots.

AWS CLI
Example 1: To describe a snapshot
The following describe-snapshots example describes the specified snapshot.

```
aws ec2 describe-snapshots \
    --snapshot-ids {{snap-1234567890abcdef0}}
```
Output:

```
{
    "Snapshots": [
        {
            "Description": "This is my snapshot",
            "Encrypted": false,
            "VolumeId": "vol-049df61146c4d7901",
            "State": "completed",
            "VolumeSize": 8,
            "StartTime": "2019-02-28T21:28:32.000Z",
            "Progress": "100%",
            "OwnerId": "123456789012",
            "SnapshotId": "snap-01234567890abcdef",
            "Tags": [
                {
                    "Key": "Stack",
                    "Value": "test"
                }
            ]
        }
    ]
}
```
For more information, see [Amazon EBS snapshots](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/EBSSnapshots.html) in the *Amazon EC2 User Guide*.
Example 2: To describe snapshots based on filters
The following describe-snapshots example uses filters to scope the results to snapshots owned by your AWS account that are in the pending state. The example uses the --query parameter to display only the snapshot IDs and the time the snapshot was started.

```
aws ec2 describe-snapshots \
    --owner-ids {{self}} \
    --filters {{Name=status,Values=pending}} \
    --query {{"Snapshots[*].{ID:SnapshotId,Time:StartTime}"}}
```
Output:

```
[
    {
        "ID": "snap-1234567890abcdef0",
        "Time": "2019-08-04T12:48:18.000Z"
    },
    {
        "ID": "snap-0a1b2c3d4e5f6a7b8",
        "Time": "2019-08-04T02:45:16.000Z"
    }
]
```
The following describe-snapshots example uses filters to scope the results to snapshots created from the specified volume. The example uses the --query parameter to display only the snapshot IDs.
