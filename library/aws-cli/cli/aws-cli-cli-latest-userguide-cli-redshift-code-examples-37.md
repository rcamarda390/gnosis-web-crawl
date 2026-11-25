---
title: "Amazon Redshift examples using AWS CLI: revoke-cluster-security-group-ingress"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Redshift examples using AWS CLI: revoke-cluster-security-group-ingress."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples-36.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples-38.md
---

# Amazon Redshift examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Redshift examples using AWS CLI: revoke-cluster-security-group-ingress.

## revoke-cluster-security-group-ingress

<a name="redshift_RevokeClusterSecurityGroupIngress_cli_topic"></a>

The following code example shows how to use revoke-cluster-security-group-ingress.

AWS CLI
Example 1: To revoke access from an EC2 security group
The following revoke-cluster-security-group-ingress example revokes access to a named Amazon EC2 security group.

```
aws redshift revoke-cluster-security-group-ingress \
    --cluster-security-group-name {{mysecuritygroup}} \
    --ec2-security-group-name {{myec2securitygroup}} \
    --ec2-security-group-owner-id {{123456789012}}
```
Output:

```
{
    "ClusterSecurityGroup": {
        "ClusterSecurityGroupName": "mysecuritygroup",
        "Description": "This is my cluster security group",
        "EC2SecurityGroups": [],
        "IPRanges": [],
        "Tags": []
    }
}
```
For more information, see [Configuring security group communication settings for an Amazon Redshift cluster or an Amazon Redshift Serverless workgroup](https://docs.aws.amazon.com/redshift/latest/mgmt/rs-security-group-public-private.html) in the *Amazon Redshift Cluster Management Guide*.
Example 2: To revoke access to a CIDR range
The following revoke-cluster-security-group-ingress example revokes access to a CIDR range.

```
aws redshift revoke-cluster-security-group-ingress \
    --cluster-security-group-name {{mysecuritygroup}} \
    --cidrip {{192.168.100.100/32}}
```
Output:

## revoke-cluster-security-group-ingress (cont. 1)

```
{
    "ClusterSecurityGroup": {
        "ClusterSecurityGroupName": "mysecuritygroup",
        "Description": "This is my cluster security group",
        "EC2SecurityGroups": [],
        "IPRanges": [],
        "Tags": []
    }
}
```
For more information, see [Configuring security group communication settings for an Amazon Redshift cluster or an Amazon Redshift Serverless workgroup](https://docs.aws.amazon.com/redshift/latest/mgmt/rs-security-group-public-private.html) in the *Amazon Redshift Cluster Management Guide*.
+  For API details, see [RevokeClusterSecurityGroupIngress](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/revoke-cluster-security-group-ingress.html) in *AWS CLI Command Reference*.

## revoke-snapshot-access

<a name="redshift_RevokeSnapshotAccess_cli_topic"></a>

The following code example shows how to use revoke-snapshot-access.

AWS CLI
To revoke the authorization of an AWS account to restore a snapshot
The following revoke-snapshot-access example revokes the authorization of the AWS account 123456789111 to restore the snapshot my-snapshot-id. By default, the output is in JSON format.

```
aws redshift revoke-snapshot-access \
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
For more information, see [Amazon Redshift snapshots and backups](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-snapshots.html) in the *Amazon Redshift Cluster Management Guide*.
+  For API details, see [RevokeSnapshotAccess](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/revoke-snapshot-access.html) in *AWS CLI Command Reference*.
