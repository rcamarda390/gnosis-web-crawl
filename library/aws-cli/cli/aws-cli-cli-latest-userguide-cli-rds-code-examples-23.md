---
title: "Amazon RDS examples using AWS CLI: create-tenant-database"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon RDS examples using AWS CLI: create-tenant-database."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-22.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-24.md
---

# Amazon RDS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon RDS examples using AWS CLI: create-tenant-database.

## create-tenant-database

<a name="rds_CreateTenantDatabase_cli_topic"></a>

The following code example shows how to use create-tenant-database.

AWS CLI
To create a tenant database
The following create-tenant-database example creates a tenant database in an RDS for Oracle CDB instance. The master user password is read from a file named master_user_password.txt, which in this example is located in the current working directory.

```
aws rds create-tenant-database \
    --db-instance-identifier {{test-rds-oracle}} \
    --tenant-db-name {{tenant2}} \
    --master-username {{tenantadmin}} \
    --master-user-password {{file://master_user_password.txt}}
```
Contents of master_user_password.txt:

```
Example-Passw0rd
```
Output:

```
{
    "TenantDatabase": {
        "TenantDatabaseCreateTime": "2026-09-12T16:12:32.429000+00:00",
        "DBInstanceIdentifier": "test-rds-oracle",
        "TenantDBName": "TENANT2",
        "Status": "creating",
        "MasterUsername": "tenantadmin",
        "DbiResourceId": "db-ABCD1234EFGH5678IJKEXAMPLE",
        "TenantDatabaseResourceId": "tdb-ABCD1234EFGH5678IJKL90MNOPQRST1234UVWX5678YZAEXAMPLE",
        "TenantDatabaseARN": "arn:aws:rds:us-west-2:123456789012:tenant-database:tdb-abcd1234efgh5678ijkl90mnopqrst1234uvwx5678yzaexample",
        "CharacterSetName": "AL32UTF8",
        "NcharCharacterSetName": "AL16UTF16",
        "DeletionProtection": true,
        "PendingModifiedValues": {
            "MasterUserPassword": "****"
        },
        "TagList": []
    }
}
```
For more information, see [Adding an RDS for Oracle tenant database to your CDB instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/oracle-cdb-configuring.adding.pdb.html) in the *Amazon RDS User Guide*.
+  For API details, see [CreateTenantDatabase](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/create-tenant-database.html) in *AWS CLI Command Reference*.

## delete-blue-green-deployment

<a name="rds_DeleteBlueGreenDeployment_cli_topic"></a>

The following code example shows how to use delete-blue-green-deployment.

AWS CLI
Example 1: To delete resources in green environment for an RDS for MySQL DB instance
The following delete-blue-green-deployment example deletes the resources in a green environment for an RDS for MySQL DB instance.

```
aws rds delete-blue-green-deployment \
    --blue-green-deployment-identifier {{bgd-v53303651eexfake}} \
    --delete-target
```
Output:
