---
title: "Amazon Redshift examples using AWS CLI: authorize-cluster-security-group-ingress (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Redshift examples using AWS CLI: authorize-cluster-security-group-ingress (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples-3.md
---

# Amazon Redshift examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Redshift examples using AWS CLI: authorize-cluster-security-group-ingress (cont. 1).

## authorize-cluster-security-group-ingress (cont. 1)

```
{
    "ClusterSecurityGroup": {
        "ClusterSecurityGroupName": "mysecuritygroup",
        "Description": "This is my cluster security group",
        "EC2SecurityGroups": [],
        "IPRanges": [
            {
                "Status": "authorizing",
                "CIDRIP": "192.168.100.100/32",
                "Tags": []
            }
        ],
        "Tags": []
    }
}
```
For more information, see [Infrastructure security in Amazon Redshift](https://docs.aws.amazon.com/redshift/latest/mgmt/security-network-isolation.html) in the *Amazon Redshift Management Guide*.
+  For API details, see [AuthorizeClusterSecurityGroupIngress](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/authorize-cluster-security-group-ingress.html) in *AWS CLI Command Reference*.

## authorize-snapshot-access

<a name="redshift_AuthorizeSnapshotAccess_cli_topic"></a>

The following code example shows how to use authorize-snapshot-access.

AWS CLI
To authorize an AWS account to restore a snapshot
The following authorize-snapshot-access example authorizes the AWS account 123456789111 to restore the snapshot my-snapshot-id. By default, the output is in JSON format.

```
aws redshift authorize-snapshot-access \
    --snapshot-identifier {{my-snapshot-id}} \
    --account-with-restore-access {{123456789111}}
```
Output:

```
{
    "Snapshot": {
        "Status": "available",
        "SnapshotCreateTime": "2013-07-17T22:04:18.947Z",
        "EstimatedSecondsToCompletion": 0,
        "AvailabilityZone": "us-west-2a",
        "ClusterVersion": "1.0",
        "MasterUsername": "adminuser",
        "Encrypted": false,
        "OwnerAccount": "123456789012",
        "BackupProgressInMegaBytes": 11.0,
        "ElapsedTimeInSeconds": 0,
        "DBName": "dev",
        "CurrentBackupRateInMegaBytesPerSecond": 0.1534,
        "ClusterCreateTime": "2013-01-22T21:59:29.559Z",
        "ActualIncrementalBackupSizeInMegaBytes": 11.0,
        "SnapshotType": "manual",
        "NodeType": "dw.hs1.xlarge",
        "ClusterIdentifier": "mycluster",
        "TotalBackupSizeInMegaBytes": 20.0,
        "Port": 5439,
        "NumberOfNodes": 2,
        "SnapshotIdentifier": "my-snapshot-id"
    }
}
```
For more information, see [Sharing a snapshot](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-snapshot-share-snapshot.html) in the *Amazon Redshift Management Guide*.
+  For API details, see [AuthorizeSnapshotAccess](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/authorize-snapshot-access.html) in *AWS CLI Command Reference*.

## batch-delete-cluster-snapshots

<a name="redshift_BatchDeleteClusterSnapshots_cli_topic"></a>

The following code example shows how to use batch-delete-cluster-snapshots.

AWS CLI
To delete a set of cluster snapshots
The following batch-delete-cluster-snapshots example deletes a set of manual cluster snapshots.

```
aws redshift batch-delete-cluster-snapshots \
    --identifiers {{SnapshotIdentifier=mycluster-2019-11-06-14-12}} {{SnapshotIdentifier=mycluster-2019-11-06-14-20}}
```
Output:

```
{
    "Resources": [
        "mycluster-2019-11-06-14-12",
        "mycluster-2019-11-06-14-20"
    ]
}
```
For more information, see [Amazon Redshift Snapshots](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-snapshots.html) in the *Amazon Redshift Cluster Management Guide*.
+  For API details, see [BatchDeleteClusterSnapshots](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/batch-delete-cluster-snapshots.html) in *AWS CLI Command Reference*.
