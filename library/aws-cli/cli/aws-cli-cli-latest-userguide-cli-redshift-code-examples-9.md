---
title: "Amazon Redshift examples using AWS CLI: delete-cluster-snapshot"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Redshift examples using AWS CLI: delete-cluster-snapshot."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples-10.md
---

# Amazon Redshift examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Redshift examples using AWS CLI: delete-cluster-snapshot.

## delete-cluster-snapshot

<a name="redshift_DeleteClusterSnapshot_cli_topic"></a>

The following code example shows how to use delete-cluster-snapshot.

AWS CLI
To delete a cluster snapshot
The following delete-cluster-snapshot example deletes a cluster snapshot.

```
aws redshift delete-cluster-snapshot \
    --snapshot-identifier {{my-snapshot-id}}
```
Output:

```
{
    "Snapshot": {
        "SnapshotIdentifier": "my-snapshot-id",
        "ClusterIdentifier": "mycluster",
        "SnapshotCreateTime": "2013-01-22T22:20:33.548Z",
        "Status": "deleted",
        "Port": 5439,
        "AvailabilityZone": "us-west-2a",
        "ClusterCreateTime": "2013-01-22T21:59:29.559Z",
        "MasterUsername": "adminuser",
        "ClusterVersion": "1.0",
        "SnapshotType": "manual",
        "NodeType": "dc2.large",
        "NumberOfNodes": 2,
        "DBName": "dev",
        "Encrypted": false,
        "EncryptedWithHSM": false,
        "OwnerAccount": "123456789012",
        "TotalBackupSizeInMegaBytes": 20.0,
        "ActualIncrementalBackupSizeInMegaBytes": 20.0,
        "BackupProgressInMegaBytes": 20.0,
        "CurrentBackupRateInMegaBytesPerSecond": 0.0,
        "EstimatedSecondsToCompletion": -1,
        "ElapsedTimeInSeconds": 0,
        "Tags": [],
        "EnhancedVpcRouting": false,
        "MaintenanceTrackName": "current",
        "ManualSnapshotRetentionPeriod": -1
    }
}
```
For more information, see [Deleting a manual snapshot](https://docs.aws.amazon.com/redshift/latest/mgmt/snapshot-delete.html) in the *Amazon Redshift Management Guide*.
+  For API details, see [DeleteClusterSnapshot](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/delete-cluster-snapshot.html) in *AWS CLI Command Reference*.

## delete-cluster-subnet-group

<a name="redshift_DeleteClusterSubnetGroup_cli_topic"></a>

The following code example shows how to use delete-cluster-subnet-group.

AWS CLI
To delete a cluster subnet group
The following delete-cluster-subnet-group example deletes a cluster subnet group.

```
aws redshift delete-cluster-subnet-group \
    --cluster-subnet-group-name {{mysubnetgroup}}
```
This command produces no output.
For more information, see [Subnets for Redshift resources](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-cluster-subnet-groups.html) in the *Amazon Redshift Management Guide*.
+  For API details, see [DeleteClusterSubnetGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/delete-cluster-subnet-group.html) in *AWS CLI Command Reference*.

## delete-cluster

<a name="redshift_DeleteCluster_cli_topic"></a>

The following code example shows how to use delete-cluster.

AWS CLI
Example 1: To delete a cluster with no final cluster snapshot
The following delete-cluster example deletes a cluster, forcing data deletion so no final cluster snapshot is created.

```
aws redshift delete-cluster \
    --cluster-identifier {{mycluster}} \
    --skip-final-cluster-snapshot
```
Output:
