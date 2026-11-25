---
title: "Amazon RDS examples using AWS CLI: describe-source-regions (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon RDS examples using AWS CLI: describe-source-regions (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-67.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-69.md
---

# Amazon RDS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon RDS examples using AWS CLI: describe-source-regions (cont. 2).

## describe-source-regions (cont. 2)

For more information, see [Finding information about replicated backups](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/AutomatedBackups.Replicating.Describe.html) in the *Amazon RDS User Guide*.
+  For API details, see [DescribeSourceRegions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/describe-source-regions.html) in *AWS CLI Command Reference*.

## describe-tenant-databases

<a name="rds_DescribeTenantDatabases_cli_topic"></a>

The following code example shows how to use describe-tenant-databases.

AWS CLI
To describe the tenant databases in a DB instance
The following describe-tenant-databases example retrieves the details of the tenant databases in an RDS for Oracle CDB instance.

```
aws rds describe-tenant-databases \
    --db-instance-identifier {{test-rds-oracle}}
```
Output:

```
{
    "TenantDatabases": [
        {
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
            "PendingModifiedValues": {},
            "TagList": []
        }
    ]
}
```
For more information, see [Viewing tenant database details](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/oracle-cdb-configuring.describing.pdb.html) in the *Amazon RDS User Guide*.
+  For API details, see [DescribeTenantDatabases](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/describe-tenant-databases.html) in *AWS CLI Command Reference*.

## describe-valid-db-instance-modifications

<a name="rds_DescribeValidDbInstanceModifications_cli_topic"></a>

The following code example shows how to use describe-valid-db-instance-modifications.

AWS CLI
To describe valid modifications for a DB instance
The following describe-valid-db-instance-modifications example retrieves details about the valid modifications for the specified DB instance.

```
aws rds describe-valid-db-instance-modifications \
    --db-instance-identifier {{test-instance}}
```
Output:
