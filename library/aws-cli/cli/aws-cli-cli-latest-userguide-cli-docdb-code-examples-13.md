---
title: "Amazon DocumentDB examples using AWS CLI: describe-db-cluster-snapshots"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_docdb_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon DocumentDB examples using AWS CLI: describe-db-cluster-snapshots."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples-12.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples-14.md
---

# Amazon DocumentDB examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_docdb_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon DocumentDB examples using AWS CLI: describe-db-cluster-snapshots.

## describe-db-cluster-snapshots

<a name="docdb_DescribeDbClusterSnapshots_cli_topic"></a>

The following code example shows how to use describe-db-cluster-snapshots.

AWS CLI
To describe Amazon DocumentDB snapshots
The following describe-db-cluster-snapshots example displays details for the Amazon DocumentDB snapshot sample-cluster-snapshot.

```
aws docdb describe-db-cluster-snapshots \
    --db-cluster-snapshot-identifier {{sample-cluster-snapshot}}
```
Output:

```
{
    "DBClusterSnapshots": [
        {
            "AvailabilityZones": [
                "us-west-2a",
                "us-west-2b",
                "us-west-2c",
                "us-west-2d"
            ],
            "Status": "available",
            "DBClusterSnapshotArn": "arn:aws:rds:us-west-2:123456789012:cluster-snapshot:sample-cluster-snapshot",
            "SnapshotCreateTime": "2019-03-15T20:41:26.515Z",
            "SnapshotType": "manual",
            "DBClusterSnapshotIdentifier": "sample-cluster-snapshot",
            "DBClusterIdentifier": "sample-cluster",
            "MasterUsername": "master-user",
            "StorageEncrypted": false,
            "VpcId": "vpc-91280df6",
            "EngineVersion": "3.6.0",
            "PercentProgress": 100,
            "Port": 0,
            "Engine": "docdb",
            "ClusterCreateTime": "2019-03-15T20:29:58.836Z"
        }
    ]
}
```
For more information, see [DescribeDBClusterSnapshots](https://docs.aws.amazon.com/documentdb/latest/developerguide/API_DescribeDBClusterSnapshots.html) in the *Amazon DocumentDB Developer Guide*.
+  For API details, see [DescribeDbClusterSnapshots](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/docdb/describe-db-cluster-snapshots.html) in *AWS CLI Command Reference*.

## describe-db-clusters

<a name="docdb_DescribeDbClusters_cli_topic"></a>

The following code example shows how to use describe-db-clusters.

AWS CLI
To get detailed information about one or more Amazon DocumentDB clusters.
The following describe-db-clusters example displays details for the Amazon DocumentDB cluster sample-cluster. By omitting the --db-cluster-identifier parameter you can get information of up to 100 clusters.

```
aws docdb describe-db-clusters \
    --db-cluster-identifier {{sample-cluster}}
```
Output:
