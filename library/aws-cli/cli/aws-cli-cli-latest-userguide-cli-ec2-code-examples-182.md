---
title: "Amazon EC2 examples using AWS CLI: describe-snapshots (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: describe-snapshots (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-181.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-183.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: describe-snapshots (cont. 1).

## describe-snapshots (cont. 1)

```
aws ec2 describe-snapshots \
    --filters {{Name=volume-id,Values=049df61146c4d7901}} \
    --query {{"Snapshots[*].[SnapshotId]"}} \
    --output {{text}}
```
Output:

```
[
    [
        "snap-1234567890abcdef0"
    ],
    [
        "snap-08637175a712c3fb9"
    ],
    ...
]
```
For additional examples using filters, see [Listing and filtering your resources](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_Filtering.html#Filtering_Resources_CLI) in the *Amazon EC2 User Guide*.
Example 3: To describe snapshots based on tags
The following describe-snapshots example uses tag filters to scope the results to snapshots that have the tag Stack=Prod.

```
aws ec2 describe-snapshots \
    --filters {{Name=tag:Stack,Values=prod}}
```
Output:

```
{
    "Snapshots": [
        {
            "Description": "This is my prod snapshot",
            "Encrypted": false,
            "VolumeId": "vol-049df61146c4d7901",
            "State": "completed",
            "VolumeSize": 8,
            "StartTime": "2019-02-28T21:28:32.000Z",
            "Progress": "100%",
            "OwnerId": "123456789012",
            "SnapshotId": "snap-0abcdef1234567890",
            "Tags": [
                {
                    "Key": "Stack",
                    "Value": "prod"
                }
            ]
        }
    ]
}
```
For additional examples using tag filters, see [Working with tags](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_Tags.html) in the *Amazon EC2 User Guide*.
Example 4: To describe snapshots based on age
The following describe-snapshots example uses JMESPath expressions to describe all snapshots created by your AWS account before the specified date. It displays only the snapshot IDs.

```
aws ec2 describe-snapshots \
    --owner-ids {{123456789012}} \
    --query {{"Snapshots[?(StartTime<='2020-03-31')].[SnapshotId]"}}
```
Output:

## describe-snapshots (cont. 2)

```
[
    [
        "snap-1234567890abcdef0"
    ],
    [
        "snap-08637175a712c3fb9"
    ]
]
```
For additional examples using filters, see [Listing and filtering your resources](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_Filtering.html#Filtering_Resources_CLI) in the *Amazon EC2 User Guide*.
Example 5: To view only archived snapshots
The following describe-snapshots example lists only snapshots that are stored in the archive tier.

```
aws ec2 describe-snapshots \
    --filters {{"Name=storage-tier,Values=archive"}}
```
Output:

```
{
    "Snapshots": [
        {
            "Description": "Snap A",
            "Encrypted": false,
            "VolumeId": "vol-01234567890aaaaaa",
            "State": "completed",
            "VolumeSize": 8,
            "StartTime": "2021-09-07T21:00:00.000Z",
            "Progress": "100%",
            "OwnerId": "123456789012",
            "SnapshotId": "snap-01234567890aaaaaa",
            "StorageTier": "archive",
            "Tags": []
        }
    ]
}
```
For more information, see [View archived Amazon EBS snapshots](https://docs.aws.amazon.com/ebs/latest/userguide/view-archived-snapshot.html) in the *Amazon EBS User Guide*.
+  For API details, see [DescribeSnapshots](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-snapshots.html) in *AWS CLI Command Reference*.
