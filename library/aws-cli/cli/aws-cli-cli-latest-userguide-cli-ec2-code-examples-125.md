---
title: "Amazon EC2 examples using AWS CLI: describe-import-snapshot-tasks"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: describe-import-snapshot-tasks."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-124.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-126.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: describe-import-snapshot-tasks.

## describe-import-snapshot-tasks

<a name="ec2_DescribeImportSnapshotTasks_cli_topic"></a>

The following code example shows how to use describe-import-snapshot-tasks.

AWS CLI
To monitor an import snapshot task
The following describe-import-snapshot-tasks example checks the status of the specified import snapshot task.

```
aws ec2 describe-import-snapshot-tasks \
    --import-task-ids {{import-snap-1234567890abcdef0}}
```
The following example output is for an import snapshot task that is in progress.
Output:

```
{
    "ImportSnapshotTasks": [
        {
            "Description": "My server VMDK",
            "ImportTaskId": "import-snap-1234567890abcdef0",
            "SnapshotTaskDetail": {
                "Description": "My server VMDK",
                "DiskImageSize": 705638400.0,
                "Format": "VMDK",
                "Progress": "42",
                "Status": "active",
                "StatusMessage": "downloading/converting",
                "UserBucket": {
                    "S3Bucket": "my-import-bucket",
                    "S3Key": "vms/my-server-vm.vmdk"
                }
            }
        }
    ]
}
```
The following example output is for an import snapshot task that is completed. The ID of the resulting snapshot is provided by SnapshotId.
Output:

## describe-import-snapshot-tasks (cont. 1)

```
{
    "ImportSnapshotTasks": [
        {
            "Description": "My server VMDK",
            "ImportTaskId": "import-snap-1234567890abcdef0",
            "SnapshotTaskDetail": {
                "Description": "My server VMDK",
                "DiskImageSize": 705638400.0,
                "Format": "VMDK",
                "SnapshotId": "snap-1234567890abcdef0",
                "Status": "completed",
                "UserBucket": {
                    "S3Bucket": "my-import-bucket",
                    "S3Key": "vms/my-server-vm.vmdk"
                }
            }
        }
    ]
}
```
For more information, see [Import a disk as an EBS snapshot using VM Import/Export](https://docs.aws.amazon.com/vm-import/latest/userguide/vmimport-import-snapshot.html) in the *VM Import/Export User Guide*.
+  For API details, see [DescribeImportSnapshotTasks](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-import-snapshot-tasks.html) in *AWS CLI Command Reference*.

## describe-instance-attribute

<a name="ec2_DescribeInstanceAttribute_cli_topic"></a>

The following code example shows how to use describe-instance-attribute.

AWS CLI
Example 1: To describe the instance type
The following describe-instance-attribute example describes the instance type of the specified instance.

```
aws ec2 describe-instance-attribute \
    --instance-id {{i-1234567890abcdef0}} \
    --attribute {{instanceType}}
```
Output:

```
{
    "InstanceId": "i-1234567890abcdef0",
    "InstanceType": {
        "Value": "t1.micro"
    }
}
```
For more information, see [Amazon EC2 instance type changes](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-resize.html) in the *Amazon EC2 User Guide*.
Example 2: To describe the disableApiTermination attribute
The following describe-instance-attribute example describes the disableApiTermination attribute of the specified instance.

```
aws ec2 describe-instance-attribute \
    --instance-id {{i-1234567890abcdef0}} \
    --attribute {{disableApiTermination}}
```
Output:

```
{
    "InstanceId": "i-1234567890abcdef0",
    "DisableApiTermination": {
        "Value": false
    }
}
```
For more information, see [Change instance termination protection](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_ChangingDisableAPITermination.html) in the *Amazon EC2 User Guide*.
Example 3: To describe the block device mapping for an instance
The following describe-instance-attribute example describes the blockDeviceMapping attribute of the specified instance.

```
aws ec2 describe-instance-attribute \
    --instance-id {{i-1234567890abcdef0}} \
    --attribute {{blockDeviceMapping}}
```
Output:
