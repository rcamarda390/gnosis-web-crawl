---
title: "Amazon DocumentDB examples using AWS CLI: create-db-cluster-parameter-group"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_docdb_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon DocumentDB examples using AWS CLI: create-db-cluster-parameter-group."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples-4.md
---

# Amazon DocumentDB examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_docdb_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon DocumentDB examples using AWS CLI: create-db-cluster-parameter-group.

## create-db-cluster-parameter-group

<a name="docdb_CreateDbClusterParameterGroup_cli_topic"></a>

The following code example shows how to use create-db-cluster-parameter-group.

AWS CLI
To create an Amazon DocumentDB cluster parameter group
The following create-db-cluster-parameter-group example creates the DB cluster parameter group sample-parameter-group using the docdb3.6 family.

```
aws docdb create-db-cluster-parameter-group \
    --db-cluster-parameter-group-name {{sample-parameter-group}} \
    --db-parameter-group-family {{docdb3.6}} \
    --description {{"Sample parameter group based on docdb3.6"}}
```
Output:

```
{
    "DBClusterParameterGroup": {
        "Description": "Sample parameter group based on docdb3.6",
        "DBParameterGroupFamily": "docdb3.6",
        "DBClusterParameterGroupArn": "arn:aws:rds:us-west-2:123456789012:cluster-pg:sample-parameter-group",
        "DBClusterParameterGroupName": "sample-parameter-group"
    }
}
```
For more information, see [Creating an Amazon DocumentDB Cluster Parameter Group](https://docs.aws.amazon.com/documentdb/latest/developerguide/db-cluster-parameter-group-create.html) in the *Amazon DocumentDB Developer Guide*.
+  For API details, see [CreateDbClusterParameterGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/docdb/create-db-cluster-parameter-group.html) in *AWS CLI Command Reference*.

## create-db-cluster-snapshot

<a name="docdb_CreateDbClusterSnapshot_cli_topic"></a>

The following code example shows how to use create-db-cluster-snapshot.

AWS CLI
To create a manual Amazon DocumentDB cluster snapshot
The following create-db-cluster-snapshot example creates an Amazon DB cluster snapshot named sample-cluster-snapshot.

```
aws docdb create-db-cluster-snapshot \
    --db-cluster-identifier {{sample-cluster}} \
    --db-cluster-snapshot-identifier {{sample-cluster-snapshot}}
```
Output:

```
{
    "DBClusterSnapshot": {
        "MasterUsername": "master-user",
        "SnapshotCreateTime": "2019-03-18T18:27:14.794Z",
        "AvailabilityZones": [
            "us-west-2a",
            "us-west-2b",
            "us-west-2c",
            "us-west-2d",
            "us-west-2e",
            "us-west-2f"
        ],
        "SnapshotType": "manual",
        "DBClusterSnapshotArn": "arn:aws:rds:us-west-2:123456789012:cluster-snapshot:sample-cluster-snapshot",
        "EngineVersion": "3.6.0",
        "PercentProgress": 0,
        "DBClusterSnapshotIdentifier": "sample-cluster-snapshot",
        "Engine": "docdb",
        "DBClusterIdentifier": "sample-cluster",
        "Status": "creating",
        "ClusterCreateTime": "2019-03-15T20:29:58.836Z",
        "Port": 0,
        "StorageEncrypted": false,
        "VpcId": "vpc-91280df6"
    }
}
```
For more information, see [Creating a Manual Cluster Snapshot](https://docs.aws.amazon.com/documentdb/latest/developerguide/backup-restore.db-cluster-snapshot-create.html) in the *Amazon DocumentDB Developer Guide*.
+  For API details, see [CreateDbClusterSnapshot](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/docdb/create-db-cluster-snapshot.html) in *AWS CLI Command Reference*.

## create-db-cluster

<a name="docdb_CreateDbCluster_cli_topic"></a>

The following code example shows how to use create-db-cluster.

AWS CLI
To create an Amazon DocumentDB cluster
The following create-db-cluster example creates an Amazon DocumentDB cluster named sample-cluster with the preferred maintenance window on Sundays between 20:30 and 11:00.

```
aws docdb create-db-cluster \
    --db-cluster-identifier {{sample-cluster}} \
    --engine {{docdb}} \
    --{{master-user}}name master-user \
    --master-user-{{password}} password \
    --preferred-maintenance-window {{Sun:20:30-Sun:21:00}}
```
Output:
