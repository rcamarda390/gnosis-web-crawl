---
title: "Amazon RDS examples using AWS CLI: describe-db-snapshot-attributes"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon RDS examples using AWS CLI: describe-db-snapshot-attributes."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-56.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-58.md
---

# Amazon RDS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon RDS examples using AWS CLI: describe-db-snapshot-attributes.

## describe-db-snapshot-attributes

<a name="rds_DescribeDbSnapshotAttributes_cli_topic"></a>

The following code example shows how to use describe-db-snapshot-attributes.

AWS CLI
To describe the attribute names and values for a DB snapshot
The following describe-db-snapshot-attributes example describes the attribute names and values for a DB snapshot.

```
aws rds describe-db-snapshot-attributes \
    --db-snapshot-identifier {{mydbsnapshot}}
```
Output:

```
{
    "DBSnapshotAttributesResult": {
        "DBSnapshotIdentifier": "mydbsnapshot",
        "DBSnapshotAttributes": [
            {
                "AttributeName": "restore",
                "AttributeValues": [
                    "123456789111",
                    "123456789222"
                ]
            }
        ]
    }
}
```
For more information, see [Sharing a DB Snapshot](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ShareSnapshot.html) in the *Amazon RDS User Guide*.
+  For API details, see [DescribeDbSnapshotAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/describe-db-snapshot-attributes.html) in *AWS CLI Command Reference*.

## describe-db-snapshot-tenant-databases

<a name="rds_DescribeDbSnapshotTenantDatabases_cli_topic"></a>

The following code example shows how to use describe-db-snapshot-tenant-databases.

AWS CLI
To describe the tenant databases in a DB snapshot
The following describe-db-snapshot-tenant-databases example retrieves the details of the tenant databases contained in a snapshot of an RDS for Oracle CDB instance.

```
aws rds describe-db-snapshot-tenant-databases \
    --db-snapshot-identifier {{final-snap-test}}
```
Output:

## describe-db-snapshot-tenant-databases (cont. 1)

```
{
    "DBSnapshotTenantDatabases": [
        {
            "DBSnapshotIdentifier": "final-snap-test",
            "DBInstanceIdentifier": "test-rds-oracle",
            "DbiResourceId": "db-ABCD1234EFGH5678IJKEXAMPLE",
            "EngineName": "oracle-se2-cdb",
            "SnapshotType": "manual",
            "TenantDBName": "ORCL",
            "MasterUsername": "admin",
            "TenantDatabaseResourceId": "tdb-QRST5678UVWX1234YZAB90CDEFGHIJ5678KLMN1234OPQEXAMPLE",
            "CharacterSetName": "AL16UTF16",
            "DBSnapshotTenantDatabaseARN": "arn:aws:rds:us-west-2:123456789012:snapshot-tenant-database:final-snap-test:tdb-qrst5678uvwx1234yzab90cdefghij5678klmn1234opqexample",
            "TagList": []
        },
        {
            "DBSnapshotIdentifier": "final-snap-test",
            "DBInstanceIdentifier": "test-rds-oracle",
            "DbiResourceId": "db-ABCD1234EFGH5678IJKEXAMPLE",
            "EngineName": "oracle-se2-cdb",
            "SnapshotType": "manual",
            "TenantDBName": "TENANT2",
            "MasterUsername": "tenantadmin",
            "TenantDatabaseResourceId": "tdb-ABCD1234EFGH5678IJKL90MNOPQRST1234UVWX5678YZAEXAMPLE",
            "CharacterSetName": "AL16UTF16",
            "DBSnapshotTenantDatabaseARN": "arn:aws:rds:us-west-2:123456789012:snapshot-tenant-database:final-snap-test:tdb-abcd1234efgh5678ijkl90mnopqrst1234uvwx5678yzaexample",
            "TagList": []
        }
    ]
}
```
For more information, see [Restoring to a DB instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_RestoreFromSnapshot.html) in the *Amazon RDS User Guide*.
+  For API details, see [DescribeDbSnapshotTenantDatabases](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/describe-db-snapshot-tenant-databases.html) in *AWS CLI Command Reference*.
