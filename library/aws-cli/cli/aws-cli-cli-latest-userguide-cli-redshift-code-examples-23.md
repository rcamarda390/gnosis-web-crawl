---
title: "Amazon Redshift examples using AWS CLI: describe-storage"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Redshift examples using AWS CLI: describe-storage."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples-22.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples-24.md
---

# Amazon Redshift examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Redshift examples using AWS CLI: describe-storage.

## describe-storage

<a name="redshift_DescribeStorage_cli_topic"></a>

The following code example shows how to use describe-storage.

AWS CLI
To describe storage
The following describe-storage example displays details about the backup storage and provisional storage sizes for the account.

```
aws redshift describe-storage
```
Output:

```
{
    "TotalBackupSizeInMegaBytes": 193149.0,
    "TotalProvisionedStorageInMegaBytes": 655360.0
}
```
For more information, see [Managing Snapshot Storage](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-snapshots.html#managing-snapshot-storage) in the *Amazon Redshift Cluster Management Guide*.
+  For API details, see [DescribeStorage](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/describe-storage.html) in *AWS CLI Command Reference*.

## describe-table-restore-status

<a name="redshift_DescribeTableRestoreStatus_cli_topic"></a>

The following code example shows how to use describe-table-restore-status.

AWS CLI
To describe status of table restore requests from a cluster snapshot
The following describe-table-restore-status example displays details for table restore requests made for the specified cluster.

```
aws redshift describe-table-restore-status \
    --cluster-identifier {{mycluster}}
```
Output:

```
{
    "TableRestoreStatusDetails": [
        {
            "TableRestoreRequestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "Status": "IN_PROGRESS",
            "RequestTime": "2019-12-27T18:22:12.257Z",
            "ClusterIdentifier": "mycluster",
            "SnapshotIdentifier": "mysnapshotid",
            "SourceDatabaseName": "dev",
            "SourceSchemaName": "public",
            "SourceTableName": "mytable",
            "TargetDatabaseName": "dev",
            "TargetSchemaName": "public",
            "NewTableName": "mytable-clone"
        }
    ]
}
```
For more information, see [Restoring a Table from a Snapshot](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-snapshot-restore-table-from-snapshot.html) in the *Amazon Redshift Cluster Management Guide*.
+  For API details, see [DescribeTableRestoreStatus](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/describe-table-restore-status.html) in *AWS CLI Command Reference*.

## describe-tags

<a name="redshift_DescribeTags_cli_topic"></a>

The following code example shows how to use describe-tags.

AWS CLI
To describe tags
The following describe-tags example displays the resources the specified cluster associated with the specified tag names and values.

```
aws redshift describe-tags \
    --resource-name {{arn:aws:redshift:us-west-2:123456789012:cluster:mycluster}} \
    --tag-keys {{clustertagkey}} \
    --tag-values {{clustertagvalue}}
```
Output:

```
{
    "TaggedResources": [
        {
            "Tag": {
                "Key": "clustertagkey",
                "Value": "clustertagvalue"
            },
            "ResourceName": "arn:aws:redshift:us-west-2:123456789012:cluster:mycluster",
            "ResourceType": "cluster"
        }
    ]
}
```
For more information, see [Tagging Resources in Amazon Redshift](https://docs.aws.amazon.com/redshift/latest/mgmt/amazon-redshift-tagging.html) in the *Amazon Redshift Cluster Management Guide*.
+  For API details, see [DescribeTags](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/describe-tags.html) in *AWS CLI Command Reference*.

## disable-snapshot-copy

<a name="redshift_DisableSnapshotCopy_cli_topic"></a>

The following code example shows how to use disable-snapshot-copy.

AWS CLI
To disable snapshot copy for a cluster
The following disable-snapshot-copy example disables the automatic copy of a snapshot for the specified cluster.

```
aws redshift disable-snapshot-copy \
    --cluster-identifier {{mycluster}}
```
Output:
