---
title: "Amazon RDS examples using AWS CLI: restore-db-cluster-from-s3"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon RDS examples using AWS CLI: restore-db-cluster-from-s3."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-88.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-90.md
---

# Amazon RDS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon RDS examples using AWS CLI: restore-db-cluster-from-s3.

## restore-db-cluster-from-s3

<a name="rds_RestoreDbClusterFromS3_cli_topic"></a>

The following code example shows how to use restore-db-cluster-from-s3.

AWS CLI
To restore an Amazon Aurora DB cluster from Amazon S3
The following restore-db-cluster-from-s3 example restores an Amazon Aurora MySQL version 5.7-compatible DB cluster from a MySQL 5.7 DB backup file in Amazon S3.

```
aws rds restore-db-cluster-from-s3 \
    --db-cluster-identifier {{cluster-s3-restore}} \
    --engine {{aurora-mysql}} \
    --master-username {{admin}} \
    --master-user-password {{mypassword}} \
    --s3-bucket-name {{amzn-s3-demo-bucket}} \
    --s3-prefix {{test-backup}} \
    --s3-ingestion-role-arn {{arn:aws:iam::123456789012:role/service-role/TestBackup}} \
    --source-engine {{mysql}} \
    --source-engine-version {{5.7.28}}
```
Output:

## restore-db-cluster-from-s3 (cont. 1)

```
{
    "DBCluster": {
        "AllocatedStorage": 1,
        "AvailabilityZones": [
            "us-west-2c",
            "us-west-2a",
            "us-west-2b"
        ],
        "BackupRetentionPeriod": 1,
        "DBClusterIdentifier": "cluster-s3-restore",
        "DBClusterParameterGroup": "default.aurora-mysql5.7",
        "DBSubnetGroup": "default",
        "Status": "creating",
        "Endpoint": "cluster-s3-restore.cluster-co3xyzabc123.us-west-2.rds.amazonaws.com",
        "ReaderEndpoint": "cluster-s3-restore.cluster-ro-co3xyzabc123.us-west-2.rds.amazonaws.com",
        "MultiAZ": false,
        "Engine": "aurora-mysql",
        "EngineVersion": "5.7.12",
        "Port": 3306,
        "MasterUsername": "admin",
        "PreferredBackupWindow": "11:15-11:45",
        "PreferredMaintenanceWindow": "thu:12:19-thu:12:49",
        "ReadReplicaIdentifiers": [],
        "DBClusterMembers": [],
        "VpcSecurityGroups": [
            {
                "VpcSecurityGroupId": "sg-########",
                "Status": "active"
            }
        ],
        "HostedZoneId": "Z1PVIF0EXAMPLE",
        "StorageEncrypted": false,
        "DbClusterResourceId": "cluster-SU5THYQQHOWCXZZDGXREXAMPLE",
        "DBClusterArn": "arn:aws:rds:us-west-2:123456789012:cluster:cluster-s3-restore",
        "AssociatedRoles": [],
        "IAMDatabaseAuthenticationEnabled": false,
        "ClusterCreateTime": "2020-07-27T14:22:08.095Z",
        "EngineMode": "provisioned",
        "DeletionProtection": false,
        "HttpEndpointEnabled": false,
        "CopyTagsToSnapshot": false,
        "CrossAccountClone": false,
        "DomainMemberships": []
    }
}
```
For more information, see [Migrating Data from MySQL by Using an Amazon S3 Bucket](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/AuroraMySQL.Migrating.ExtMySQL.S3.html) in the *Amazon Aurora User Guide*.

## restore-db-cluster-from-s3 (cont. 2)

+  For API details, see [RestoreDbClusterFromS3](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/restore-db-cluster-from-s3.html) in *AWS CLI Command Reference*.

## restore-db-cluster-from-snapshot

<a name="rds_RestoreDbClusterFromSnapshot_cli_topic"></a>

The following code example shows how to use restore-db-cluster-from-snapshot.

AWS CLI
To restore a DB cluster from a snapshot
The following restore-db-cluster-from-snapshot example restores an Aurora PostgreSQL DB cluster compatible with PostgreSQL version 10.7 from a DB cluster snapshot named test-instance-snapshot.

```
aws rds restore-db-cluster-from-snapshot \
    --db-cluster-identifier {{newdbcluster}} \
    --snapshot-identifier {{test-instance-snapshot}} \
    --engine {{aurora-postgresql}} \
    --engine-version {{10.7}}
```
Output:
