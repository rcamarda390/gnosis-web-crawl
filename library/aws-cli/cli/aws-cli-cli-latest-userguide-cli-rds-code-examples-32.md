---
title: "Amazon RDS examples using AWS CLI: delete-global-cluster"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon RDS examples using AWS CLI: delete-global-cluster."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-31.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-33.md
---

# Amazon RDS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon RDS examples using AWS CLI: delete-global-cluster.

## delete-global-cluster

<a name="rds_DeleteGlobalCluster_cli_topic"></a>

The following code example shows how to use delete-global-cluster.

AWS CLI
To delete a global DB cluster
The following delete-global-cluster example deletes an Aurora MySQL-compatible global DB cluster. The output shows the cluster that you're deleting, but subsequent describe-global-clusters commands don't list that DB cluster.

```
aws rds delete-global-cluster \
    --global-cluster-identifier {{myglobalcluster}}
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
        "DeletionProtection": false,
        "GlobalClusterMembers": []
    }
}
```
For more information, see [Deleting an Aurora global database](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-global-database-deleting.html) in the *Amazon Aurora User Guide*.
+  For API details, see [DeleteGlobalCluster](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/delete-global-cluster.html) in *AWS CLI Command Reference*.

## delete-option-group

<a name="rds_DeleteOptionGroup_cli_topic"></a>

The following code example shows how to use delete-option-group.

AWS CLI
To delete an option group
The following delete-option-group example deletes the specified option group.

```
aws rds delete-option-group \
    --option-group-name {{myoptiongroup}}
```
This command produces no output.
For more information, see [Deleting an Option Group](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_WorkingWithOptionGroups.html#USER_WorkingWithOptionGroups.Delete) in the *Amazon RDS User Guide*.
+  For API details, see [DeleteOptionGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/delete-option-group.html) in *AWS CLI Command Reference*.

## delete-tenant-database

<a name="rds_DeleteTenantDatabase_cli_topic"></a>

The following code example shows how to use delete-tenant-database.

AWS CLI
To delete a tenant database
The following delete-tenant-database example deletes a tenant database from an RDS for Oracle CDB instance and takes a final snapshot of it.

```
aws rds delete-tenant-database \
    --db-instance-identifier {{test-rds-oracle}} \
    --tenant-db-name {{tenant2}} \
    --final-db-snapshot-identifier {{final-snap-test}}
```
Output:

```
{
    "TenantDatabase": {
        "TenantDatabaseCreateTime": "2026-09-12T16:12:32.429000+00:00",
        "DBInstanceIdentifier": "test-rds-oracle",
        "TenantDBName": "TENANT2",
        "Status": "deleting",
        "MasterUsername": "tenantadmin",
        "DbiResourceId": "db-ABCD1234EFGH5678IJKEXAMPLE",
        "TenantDatabaseResourceId": "tdb-ABCD1234EFGH5678IJKL90MNOPQRST1234UVWX5678YZAEXAMPLE",
        "TenantDatabaseARN": "arn:aws:rds:us-west-2:123456789012:tenant-database:tdb-abcd1234efgh5678ijkl90mnopqrst1234uvwx5678yzaexample",
        "CharacterSetName": "AL32UTF8",
        "NcharCharacterSetName": "AL16UTF16",
        "DeletionProtection": false,
        "PendingModifiedValues": {},
        "TagList": []
    }
}
```
For more information, see [Deleting an RDS for Oracle tenant database from your CDB](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/oracle-cdb-configuring.deleting.pdb.html) in the *Amazon RDS User Guide*.
+  For API details, see [DeleteTenantDatabase](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/delete-tenant-database.html) in *AWS CLI Command Reference*.
