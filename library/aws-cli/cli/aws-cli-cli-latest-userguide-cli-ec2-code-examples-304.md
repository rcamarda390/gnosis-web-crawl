---
title: "Amazon EC2 examples using AWS CLI: restore-snapshot-from-recycle-bin"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: restore-snapshot-from-recycle-bin."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-303.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-305.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: restore-snapshot-from-recycle-bin.

## restore-snapshot-from-recycle-bin

<a name="ec2_RestoreSnapshotFromRecycleBin_cli_topic"></a>

The following code example shows how to use restore-snapshot-from-recycle-bin.

AWS CLI
To restore snapshots from the Recycle Bin
The following restore-snapshot-from-recycle-bin example restores a snapshot from the Recycle Bin. When you restore a snapshot from the Recycle Bin, the snapshot is immediately available for use, and it is removed from the Recycle Bin. You can use a restored snapshot in the same way that you use any other snapshot in your account.

```
aws ec2 restore-snapshot-from-recycle-bin \
    --snapshot-id {{snap-01234567890abcdef}}
```
Output:

```
{
    "SnapshotId": "snap-01234567890abcdef",
    "Description": "Monthly data backup snapshot",
    "Encrypted": false,
    "OwnerId": "123456789012",
    "Progress": "99%",
    "StartTime": "2021-12-01T13:00:00.000000+00:00",
    "State": "recovering",
    "VolumeId": "vol-ffffffff",
    "VolumeSize": 30
}
```
For more information about Recycle Bin, see [Recover deleted snapshots from the Recycle Bin](https://docs.aws.amazon.com/ebs/latest/userguide/recycle-bin-working-with-snaps.html) in the *Amazon EBS User Guide*.
+  For API details, see [RestoreSnapshotFromRecycleBin](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/restore-snapshot-from-recycle-bin.html) in *AWS CLI Command Reference*.

## restore-snapshot-tier

<a name="ec2_RestoreSnapshotTier_cli_topic"></a>

The following code example shows how to use restore-snapshot-tier.

AWS CLI
Example 1: To permanently restore an archived snapshot
The following restore-snapshot-tier example permanently restores the specified snapshot. Specify the --snapshot-id and include the permanent-restore option.

```
aws ec2 restore-snapshot-tier \
    --snapshot-id {{snap-01234567890abcedf}} \
    --permanent-restore
```
Output:

```
{
    "SnapshotId": "snap-01234567890abcedf",
    "IsPermanentRestore": true
}
```
For more information about snapshot archiving, see [Archive Amazon EBS snapshots](https://docs.aws.amazon.com/ebs/latest/userguide/snapshot-archive.html) in the *Amazon EBS User Guide*.
Example 2: To temporarily restore an archived snapshot
The following restore-snapshot-tier example temporarily restores the specified snapshot. Omit the --permanent-restore option. Specify the --snapshot-id and, for temporary-restore-days, specify the number of days for which to restore the snapshot. temporary-restore-days must be specified in days. The allowed range is 1 to 180. If you do not specify a value, it defaults to 1 day.

```
aws ec2 restore-snapshot-tier \
    --snapshot-id {{snap-01234567890abcedf}} \
    --temporary-restore-days {{5}}
```
Output:

```
{
    "SnapshotId": "snap-01234567890abcedf",
    "RestoreDuration": 5,
    "IsPermanentRestore": false
}
```
For more information about snapshot archiving, see [Archive Amazon EBS snapshots](https://docs.aws.amazon.com/ebs/latest/userguide/snapshot-archive.html) in the *Amazon EBS User Guide*.
Example 3: To modify the restore period
The following restore-snapshot-tier example changes the restore period for the specified snapshot to 10 days.

```
aws ec2 restore-snapshot-tier \
    --snapshot-id {{snap-01234567890abcedf}} \
    --temporary-restore-days {{10}}
```
Output:
