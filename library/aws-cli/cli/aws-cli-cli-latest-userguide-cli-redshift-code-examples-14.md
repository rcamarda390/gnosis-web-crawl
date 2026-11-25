---
title: "Amazon Redshift examples using AWS CLI: describe-cluster-security-groups"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Redshift examples using AWS CLI: describe-cluster-security-groups."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples-13.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples-15.md
---

# Amazon Redshift examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Redshift examples using AWS CLI: describe-cluster-security-groups.

## describe-cluster-security-groups

<a name="redshift_DescribeClusterSecurityGroups_cli_topic"></a>

The following code example shows how to use describe-cluster-security-groups.

AWS CLI
To get a description of all cluster security groups
The following describe-cluster-security-groups example returns a description of all cluster security groups for the account. By default, the output is in JSON format.

```
aws redshift describe-cluster-security-groups
```
Output:

```
{
    "ClusterSecurityGroups": [
        {
            "Description": "default",
            "ClusterSecurityGroupName": "default",
            "EC2SecurityGroups": [],
            "IPRanges": [
                {
                    "Status": "authorized",
                    "CIDRIP": "0.0.0.0/0"
                }
            ]
        },
        {
            "Description": "This is my cluster security group",
            "ClusterSecurityGroupName": "mysecuritygroup",
            "EC2SecurityGroups": [],
            "IPRanges": []
        }
    ]
}
```
For more information, see [Infrastructure security in Amazon Redshift](https://docs.aws.amazon.com/redshift/latest/mgmt/security-network-isolation.html) in the *Amazon Redshift Management Guide*.
+  For API details, see [DescribeClusterSecurityGroups](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/describe-cluster-security-groups.html) in *AWS CLI Command Reference*.

## describe-cluster-snapshots

<a name="redshift_DescribeClusterSnapshots_cli_topic"></a>

The following code example shows how to use describe-cluster-snapshots.

AWS CLI
To get a description of all cluster snapshots
The following describe-cluster-snapshots example returns a description of all cluster snapshots for the account. By default, the output is in JSON format.

```
aws redshift describe-cluster-snapshots
```
Output:

## describe-cluster-snapshots (cont. 1)

```
{
    "Snapshots": [
        {
            "Status": "available",
            "SnapshotCreateTime": "2013-07-17T22:02:22.852Z",
            "EstimatedSecondsToCompletion": -1,
            "AvailabilityZone": "us-west-2a",
            "ClusterVersion": "1.0",
            "MasterUsername": "adminuser",
            "Encrypted": false,
            "OwnerAccount": "123456789012",
            "BackupProgressInMegaBytes": 20.0,
            "ElapsedTimeInSeconds": 0,
            "DBName": "dev",
            "CurrentBackupRateInMegaBytesPerSecond": 0.0,
            "ClusterCreateTime": "2013-01-22T21:59:29.559Z",
            "ActualIncrementalBackupSizeInMegaBytes": 20.0,
            "SnapshotType": "automated",
            "NodeType": "dw.hs1.xlarge",
            "ClusterIdentifier": "mycluster",
            "Port": 5439,
            "TotalBackupSizeInMegaBytes": 20.0,
            "NumberOfNodes": 2,
            "SnapshotIdentifier": "cm:mycluster-2013-01-22-22-04-18"
        },
        {
            "EstimatedSecondsToCompletion": 0,
            "OwnerAccount": "123456789012",
            "CurrentBackupRateInMegaBytesPerSecond": 0.1534,
            "ActualIncrementalBackupSizeInMegaBytes": 11.0,
            "NumberOfNodes": 2,
            "Status": "available",
            "ClusterVersion": "1.0",
            "MasterUsername": "adminuser",
            "AccountsWithRestoreAccess": [
                {
                    "AccountId": "123456789111"
            } ],
            "TotalBackupSizeInMegaBytes": 20.0,
            "DBName": "dev",
            "BackupProgressInMegaBytes": 11.0,
            "ClusterCreateTime": "2013-01-22T21:59:29.559Z",
            "ElapsedTimeInSeconds": 0,
            "ClusterIdentifier": "mycluster",
            "SnapshotCreateTime": "2013-07-17T22:04:18.947Z",
            "AvailabilityZone": "us-west-2a",
            "NodeType": "dw.hs1.xlarge",
            "Encrypted": false,
            "SnapshotType": "manual",
            "Port": 5439,
            "SnapshotIdentifier": "my-snapshot-id"
    } ]
}
```
