---
title: "Amazon RDS examples using AWS CLI: modify-global-cluster"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon RDS examples using AWS CLI: modify-global-cluster."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-81.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-83.md
---

# Amazon RDS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon RDS examples using AWS CLI: modify-global-cluster.

## modify-global-cluster

<a name="rds_ModifyGlobalCluster_cli_topic"></a>

The following code example shows how to use modify-global-cluster.

AWS CLI
To modify a global DB cluster
The following modify-global-cluster example enables deletion protection for an Aurora MySQL-compatible global DB cluster.

```
aws rds modify-global-cluster \
    --global-cluster-identifier {{myglobalcluster}} \
    --deletion-protection
```
Output:

```
{
    "GlobalCluster": {
        "GlobalClusterIdentifier": "myglobalcluster",
        "GlobalClusterResourceId": "cluster-f0e523bfe07aabb",
        "GlobalClusterArn": "arn:aws:rds::123456789012:global-cluster:myglobalcluster",
        "Status": "available",
        "Engine": "aurora-mysql",
        "EngineVersion": "5.7.mysql_aurora.2.07.2",
        "StorageEncrypted": false,
        "DeletionProtection": true,
        "GlobalClusterMembers": []
    }
}
```
For more information, see [Managing an Aurora global database](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-global-database-managing.html) in the *Amazon Aurora User Guide*.
+  For API details, see [ModifyGlobalCluster](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/modify-global-cluster.html) in *AWS CLI Command Reference*.

## modify-tenant-database

<a name="rds_ModifyTenantDatabase_cli_topic"></a>

The following code example shows how to use modify-tenant-database.

AWS CLI
To rename a tenant database
The following modify-tenant-database example renames a tenant database in an RDS for Oracle CDB instance.

```
aws rds modify-tenant-database \
    --db-instance-identifier {{test-rds-oracle}} \
    --tenant-db-name {{orcl}} \
    --new-tenant-db-name {{tenant2}}
```
Output:

```
{
    "TenantDatabase": {
        "TenantDatabaseCreateTime": "2026-09-12T16:02:18.011000+00:00",
        "DBInstanceIdentifier": "test-rds-oracle",
        "TenantDBName": "ORCL",
        "Status": "available",
        "MasterUsername": "admin",
        "DbiResourceId": "db-ABCD1234EFGH5678IJKEXAMPLE",
        "TenantDatabaseResourceId": "tdb-QRST5678UVWX1234YZAB90CDEFGHIJ5678KLMN1234OPQEXAMPLE",
        "TenantDatabaseARN": "arn:aws:rds:us-west-2:123456789012:tenant-database:tdb-qrst5678uvwx1234yzab90cdefghij5678klmn1234opqexample",
        "CharacterSetName": "AL32UTF8",
        "NcharCharacterSetName": "AL16UTF16",
        "DeletionProtection": false,
        "PendingModifiedValues": {
            "TenantDBName": "TENANT2"
        },
        "TagList": []
    }
}
```
For more information, see [Modifying an RDS for Oracle tenant database](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/oracle-cdb-configuring.modifying.pdb.html) in the *Amazon RDS User Guide*.
+  For API details, see [ModifyTenantDatabase](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/modify-tenant-database.html) in *AWS CLI Command Reference*.

## promote-read-replica-db-cluster

<a name="rds_PromoteReadReplicaDbCluster_cli_topic"></a>

The following code example shows how to use promote-read-replica-db-cluster.

AWS CLI
To promote a DB cluster read replica
The following promote-read-replica-db-cluster example promotes the specified read replica to become a standalone DB cluster.

```
aws rds promote-read-replica-db-cluster \
    --db-cluster-identifier {{mydbcluster-1}}
```
Output:

```
{
    "DBCluster": {
        "AllocatedStorage": 1,
        "AvailabilityZones": [
            "us-west-2a",
            "us-west-2b",
            "us-west-2c"
        ],
        "BackupRetentionPeriod": 1,
        "DatabaseName": "",
        "DBClusterIdentifier": "mydbcluster-1"
    }
}
```
For more information, see [Promoting a read replica to be a DB cluster](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/AuroraMySQL.Replication.CrossRegion.Promote.html) in the *Amazon Aurora User Guide*.
+  For API details, see [PromoteReadReplicaDbCluster](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/promote-read-replica-db-cluster.html) in *AWS CLI Command Reference*.
