---
title: "Amazon RDS examples using AWS CLI: start-export-task"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon RDS examples using AWS CLI: start-export-task."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-95.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-97.md
---

# Amazon RDS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon RDS examples using AWS CLI: start-export-task.

## start-export-task

<a name="rds_StartExportTask_cli_topic"></a>

The following code example shows how to use start-export-task.

AWS CLI
To export a snapshot to Amazon S3
The following start-export-task example exports a DB snapshot named db5-snapshot-test to the Amazon S3 bucket named amzn-s3-demo-bucket.

```
aws rds start-export-task \
    --export-task-identifier {{my-s3-export}} \
    --source-arn {{arn:aws:rds:us-west-2:123456789012:snapshot:db5-snapshot-test}} \
    --s3-bucket-name {{amzn-s3-demo-bucket}} \
    --iam-role-arn {{arn:aws:iam::123456789012:role/service-role/ExportRole}} \
    --kms-key-id {{arn:aws:kms:us-west-2:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "ExportTaskIdentifier": "my-s3-export",
    "SourceArn": "arn:aws:rds:us-west-2:123456789012:snapshot:db5-snapshot-test",
    "SnapshotTime": "2020-03-27T20:48:42.023Z",
    "S3Bucket": "amzn-s3-demo-bucket",
    "IamRoleArn": "arn:aws:iam::123456789012:role/service-role/ExportRole",
    "KmsKeyId": "arn:aws:kms:us-west-2:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "Status": "STARTING",
    "PercentProgress": 0,
    "TotalExtractedDataInGB": 0
}
```
For more information, see [Exporting a Snapshot to an Amazon S3 Bucket](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ExportSnapshot.html#USER_ExportSnapshot.Exporting) in the *Amazon RDS User Guide*.
+  For API details, see [StartExportTask](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/start-export-task.html) in *AWS CLI Command Reference*.

## stop-activity-stream

<a name="rds_StopActivityStream_cli_topic"></a>

The following code example shows how to use stop-activity-stream.

AWS CLI
To stop a database activity stream
The following stop-activity-stream example stops an activity stream in an Aurora cluster named my-pg-cluster.

```
aws rds stop-activity-stream \
    --resource-arn {{arn:aws:rds:us-west-2:1234567890123:cluster:my-pg-cluster}} \
    --apply-immediately
```
Output:

```
{
    "KmsKeyId": "arn:aws:kms:us-west-2:1234567890123:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "KinesisStreamName": "aws-rds-das-cluster-0ABCDEFGHI1JKLM2NOPQ3R4S",
    "Status": "stopping"
}
```
For more information, see [Stopping an activity stream](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/DBActivityStreams.Disabling.html) in the *Amazon Aurora User Guide*.
+  For API details, see [StopActivityStream](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/stop-activity-stream.html) in *AWS CLI Command Reference*.

## stop-db-cluster

<a name="rds_StopDbCluster_cli_topic"></a>

The following code example shows how to use stop-db-cluster.

AWS CLI
To stop a DB cluster
The following stop-db-cluster example stops a DB cluster and its DB instances.

```
aws rds stop-db-cluster \
    --db-cluster-identifier {{mydbcluster}}
```
Output:

```
{
    "DBCluster": {
        "AllocatedStorage": 1,
        "AvailabilityZones": [
            "us-west-2a",
            "us-west-2d",
            "us-west-2b"
        ],
        "BackupRetentionPeriod": 1,
        "DatabaseName": "mydb",
        "DBClusterIdentifier": "mydbcluster",
        "Status": "stopping"
    }
}
```
For more information, see [Stopping and starting an Amazon Aurora DB cluster](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-cluster-stop-start.html) in the *Amazon Aurora User Guide*.
+  For API details, see [StopDbCluster](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/stop-db-cluster.html) in *AWS CLI Command Reference*.
