---
title: "Amazon RDS examples using AWS CLI: restore-db-instance-from-s3 (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon RDS examples using AWS CLI: restore-db-instance-from-s3 (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-92.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-94.md
---

# Amazon RDS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon RDS examples using AWS CLI: restore-db-instance-from-s3 (cont. 1).

## restore-db-instance-from-s3 (cont. 1)

```
{
    "DBInstance": {
        "DBInstanceIdentifier": "restored-test-instance",
        "DBInstanceClass": "db.m4.large",
        "Engine": "mysql",
        "DBInstanceStatus": "creating",
        "MasterUsername": "master",
        "AllocatedStorage": 250,
        "PreferredBackupWindow": "08:20-08:50",
        "BackupRetentionPeriod": 1,
        "DBSecurityGroups": [],
        "VpcSecurityGroups": [
            {
                "VpcSecurityGroupId": "sg-0123456789abcdef0",
                "Status": "active"
            }
        ],
        "DBParameterGroups": [
            {
                "DBParameterGroupName": "default.mysql5.6",
                "ParameterApplyStatus": "in-sync"
            }
        ],
        "PreferredMaintenanceWindow": "tue:10:16-tue:10:46",
        "PendingModifiedValues": {
            "MasterUserPassword": "****"
        },
        "MultiAZ": false,
        "AutoMinorVersionUpgrade": true,
        "ReadReplicaDBInstanceIdentifiers": [],
        "LicenseModel": "general-public-license",
        "OptionGroupMemberships": [
            {
                "OptionGroupName": "default:mysql-5-6",
                "Status": "in-sync"
            }
        ],
        "PubliclyAccessible": false,
        "StorageType": "gp2",
        "StorageEncrypted": false,
        "DbiResourceId": "db-ABCDEFGHIJKLMNOPQRSTUEXAMPLE",
        "CACertificateIdentifier": "rds-ca-rsa2048-g1",
        "DomainMemberships": [],
        "CopyTagsToSnapshot": false,
        "MonitoringInterval": 0,
        "DBInstanceArn": "arn:aws:rds:us-west-2:123456789012:db:restored-test-instance",
        "IAMDatabaseAuthenticationEnabled": false,
        "PerformanceInsightsEnabled": false,
        "DeletionProtection": false,
        "AssociatedRoles": [],
        "TagList": []
    }
}
```

## restore-db-instance-from-s3 (cont. 2)

For more information, see [Restoring a backup into an Amazon RDS for MySQL DB instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/MySQL.Procedural.Importing.html) in the *Amazon RDS User Guide*.
For more information, see [Restoring a backup into an Amazon RDS for MySQL DB instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/MySQL.Procedural.Importing.html) in the *Amazon RDS User Guide*.
+  For API details, see [RestoreDbInstanceFromS3](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/restore-db-instance-from-s3.html) in *AWS CLI Command Reference*.

## restore-db-instance-to-point-in-time

<a name="rds_RestoreDbInstanceToPointInTime_cli_topic"></a>

The following code example shows how to use restore-db-instance-to-point-in-time.

AWS CLI
Example 1: To restore a DB instance to a point in time
The following restore-db-instance-to-point-in-time example restores test-instance to a new DB instance named restored-test-instance, as of the specified time.

```
aws rds restore-db-instance-to-point-in-time \
    --source-db-instance-identifier {{test-instance}} \
    --target-db-instance-identifier {{restored-test-instance}} \
    --restore-time {{2018-07-30T23:45:00.000Z}}
```
Output:

```
{
    "DBInstance": {
        "AllocatedStorage": 20,
        "DBInstanceArn": "arn:aws:rds:us-west-2:123456789012:db:restored-test-instance",
        "DBInstanceStatus": "creating",
        "DBInstanceIdentifier": "restored-test-instance"
    }
}
```
For more information, see [Restoring a DB instance to a specified time](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PIT.html) in the *Amazon RDS User Guide*.
Example 2: To restore a DB instance to a specified time from a replicated backup
The following restore-db-instance-to-point-in-time example restores an Oracle DB instance to the specified time from a replicated automated backup.

```
aws rds restore-db-instance-to-point-in-time \
    --source-db-instance-automated-backups-arn {{"arn:aws:rds:us-west-2:123456789012:auto-backup:ab-jkib2gfq5rv7replzadausbrktni2bn4example"}} \
    --target-db-instance-identifier {{myorclinstance-from-replicated-backup}} \
    --restore-time {{2020-12-08T18:45:00.000Z}}
```
Output:
