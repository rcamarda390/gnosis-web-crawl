---
title: "Amazon EFS examples using AWS CLI: delete-mount-target"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_efs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EFS examples using AWS CLI: delete-mount-target."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-efs-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-efs-code-examples-3.md
---

# Amazon EFS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_efs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EFS examples using AWS CLI: delete-mount-target.

## delete-mount-target

<a name="efs_DeleteMountTarget_cli_topic"></a>

The following code example shows how to use delete-mount-target.

AWS CLI
To delete a mount target
The following delete-mount-target example deletes the specified mount target.

```
aws efs delete-mount-target \
    --mount-target-id {{fsmt-f9a14450}}
```
This command produces no output.
For more information, see [Creating mount targets](https://docs.aws.amazon.com/efs/latest/ug/accessing-fs.html) in the *Amazon Elastic File System User Guide*.
+  For API details, see [DeleteMountTarget](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/efs/delete-mount-target.html) in *AWS CLI Command Reference*.

## describe-file-systems

<a name="efs_DescribeFileSystems_cli_topic"></a>

The following code example shows how to use describe-file-systems.

AWS CLI
To describe a file system
The following describe-file-systems example describes the specified file system.

```
aws efs describe-file-systems \
    --file-system-id {{fs-c7a0456e}}
```
Output:

```
{
    "FileSystems": [
        {
            "OwnerId": "123456789012",
            "CreationToken": "console-d7f56c5f-e433-41ca-8307-9d9c0example",
            "FileSystemId": "fs-c7a0456e",
            "FileSystemArn": "arn:aws:elasticfilesystem:us-west-2:123456789012:file-system/fs-48499b4d",
            "CreationTime": 1595286880.0,
            "LifeCycleState": "available",
            "Name": "my-file-system",
            "NumberOfMountTargets": 3,
            "SizeInBytes": {
                "Value": 6144,
                "Timestamp": 1600991437.0,
                "ValueInIA": 0,
                "ValueInStandard": 6144
            },
            "PerformanceMode": "generalPurpose",
            "Encrypted": true,
            "KmsKeyId": "arn:aws:kms:us-west-2:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "ThroughputMode": "bursting",
            "Tags": [
                {
                    "Key": "Name",
                    "Value": "my-file-system"
                }
            ]
        }
    ]
}
```
For more information, see [Managing Amazon EFS file systems](https://docs.aws.amazon.com/efs/latest/ug/managing.html) in the *Amazon Elastic File System User Guide*.
+  For API details, see [DescribeFileSystems](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/efs/describe-file-systems.html) in *AWS CLI Command Reference*.

## describe-mount-targets

<a name="efs_DescribeMountTargets_cli_topic"></a>

The following code example shows how to use describe-mount-targets.

AWS CLI
To describe a mount target
The following describe-mount-targets example describes the specified mount target.

```
aws efs describe-mount-targets \
    --mount-target-id {{fsmt-f9a14450}}
```
Output:

```
{
    "MountTargets": [
        {
            "OwnerId": "123456789012",
            "MountTargetId": "fsmt-f9a14450",
            "FileSystemId": "fs-c7a0456e",
            "SubnetId": "subnet-02bf4c428bexample",
            "LifeCycleState": "creating",
            "IpAddress": "10.0.1.24",
            "NetworkInterfaceId": "eni-02d542216aexample",
            "AvailabilityZoneId": "use2-az2",
            "AvailabilityZoneName": "us-west-2b",
            "VpcId": "vpc-0123456789abcdef0"
        }
    ]
}
```
For more information, see [Creating mount targets](https://docs.aws.amazon.com/efs/latest/ug/accessing-fs.html) in the *Amazon Elastic File System User Guide*.
+  For API details, see [DescribeMountTargets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/efs/describe-mount-targets.html) in *AWS CLI Command Reference*.
