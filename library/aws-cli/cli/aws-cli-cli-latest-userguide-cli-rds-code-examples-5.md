---
title: "Amazon RDS examples using AWS CLI: backtrack-db-cluster"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon RDS examples using AWS CLI: backtrack-db-cluster."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-6.md
---

# Amazon RDS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon RDS examples using AWS CLI: backtrack-db-cluster.

## backtrack-db-cluster

<a name="rds_BacktrackDbCluster_cli_topic"></a>

The following code example shows how to use backtrack-db-cluster.

AWS CLI
To backtrack an Aurora DB cluster
The following backtrack-db-cluster example backtracks the specified DB cluster sample-cluster to March 19, 2018, at 10 a.m.

```
aws rds backtrack-db-cluster \
    --db-cluster-identifier {{sample-cluster}} \
    --backtrack-to {{2018-03-19T10:00:00+00:00}}
```
Output:

```
{
    "DBClusterIdentifier": "sample-cluster",
    "BacktrackIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "BacktrackTo": "2018-03-19T10:00:00+00:00",
    "BacktrackedFrom": "2018-03-19T11:30:00.123000+00:00",
    "BacktrackRequestCreationTime": "2018-03-19T11:30:00.123000+00:00",
    "Status": "PENDING"
}
```
For more information, see [Backtracking an Aurora DB cluster](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/AuroraMySQL.Managing.Backtrack.html) in the *Amazon Aurora User Guide*.
+  For API details, see [BacktrackDbCluster](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/backtrack-db-cluster.html) in *AWS CLI Command Reference*.

## cancel-export-task

<a name="rds_CancelExportTask_cli_topic"></a>

The following code example shows how to use cancel-export-task.

AWS CLI
To cancel a snapshot export to Amazon S3
The following cancel-export-task example cancels an export task in progress that is exporting a snapshot to Amazon S3.

```
aws rds cancel-export-task \
    --export-task-identifier {{my-s3-export-1}}
```
Output:

```
{
    "ExportTaskIdentifier": "my-s3-export-1",
    "SourceArn": "arn:aws:rds:us-west-2:123456789012:snapshot:publisher-final-snapshot",
    "SnapshotTime": "2019-03-24T20:01:09.815Z",
    "S3Bucket": "amzn-s3-demo-bucket",
    "S3Prefix": "",
    "IamRoleArn": "arn:aws:iam::123456789012:role/service-role/export-snap-S3-role",
    "KmsKeyId": "arn:aws:kms:us-west-2:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "Status": "CANCELING",
    "PercentProgress": 0,
    "TotalExtractedDataInGB": 0
}
```
For more information, see [Canceling a snapshot export task](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ExportSnapshot.Canceling.html) in the *Amazon RDS User Guide* or [Canceling a snapshot export task](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_ExportSnapshot.html) in the *Amazon Aurora User Guide*.
+  For API details, see [CancelExportTask](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/cancel-export-task.html) in *AWS CLI Command Reference*.

## copy-db-cluster-parameter-group

<a name="rds_CopyDbClusterParameterGroup_cli_topic"></a>

The following code example shows how to use copy-db-cluster-parameter-group.

AWS CLI
To copy a DB cluster parameter group
The following copy-db-cluster-parameter-group example makes a copy of a DB cluster parameter group.

```
aws rds copy-db-cluster-parameter-group \
    --source-db-cluster-parameter-group-identifier {{mydbclusterpg}} \
    --target-db-cluster-parameter-group-identifier {{mydbclusterpgcopy}} \
    --target-db-cluster-parameter-group-description {{"Copy of mydbclusterpg parameter group"}}
```
Output:

```
{
    "DBClusterParameterGroup": {
        "DBClusterParameterGroupName": "mydbclusterpgcopy",
        "DBClusterParameterGroupArn": "arn:aws:rds:us-west-2:123456789012:cluster-pg:mydbclusterpgcopy",
        "DBParameterGroupFamily": "aurora-mysql5.7",
        "Description": "Copy of mydbclusterpg parameter group"
    }
}
```
For more information, see [Copying a DB Cluster Parameter Group](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_WorkingWithParamGroups.CopyingCluster.html) in the *Amazon Aurora Users Guide*.
+  For API details, see [CopyDbClusterParameterGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/copy-db-cluster-parameter-group.html) in *AWS CLI Command Reference*.
