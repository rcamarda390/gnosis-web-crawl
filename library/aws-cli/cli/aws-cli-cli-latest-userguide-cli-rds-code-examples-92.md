---
title: "Amazon RDS examples using AWS CLI: restore-db-instance-from-db-snapshot"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon RDS examples using AWS CLI: restore-db-instance-from-db-snapshot."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-91.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-93.md
---

# Amazon RDS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon RDS examples using AWS CLI: restore-db-instance-from-db-snapshot.

## restore-db-instance-from-db-snapshot

<a name="rds_RestoreDbInstanceFromDbSnapshot_cli_topic"></a>

The following code example shows how to use restore-db-instance-from-db-snapshot.

AWS CLI
To restore a DB instance from a DB snapshot
The following restore-db-instance-from-db-snapshot example creates a new DB instance named db7-new-instance with the db.t3.small DB instance class from the specified DB snapshot. The source DB instance from which the snapshot was taken uses a deprecated DB instance class, so you can't upgrade it.

```
aws rds restore-db-instance-from-db-snapshot \
    --db-instance-identifier {{db7-new-instance}} \
    --db-snapshot-identifier {{db7-test-snapshot}} \
    --db-instance-class {{db.t3.small}}
```
Output:

```
{
    "DBInstance": {
        "DBInstanceIdentifier": "db7-new-instance",
        "DBInstanceClass": "db.t3.small",
        "Engine": "mysql",
        "DBInstanceStatus": "creating",
        "PreferredMaintenanceWindow": "mon:07:37-mon:08:07",
        "PendingModifiedValues": {},
        "MultiAZ": false,
        "EngineVersion": "5.7.22",
        "AutoMinorVersionUpgrade": true,
        "ReadReplicaDBInstanceIdentifiers": [],
        "LicenseModel": "general-public-license",
        "DBInstanceArn": "arn:aws:rds:us-west-2:123456789012:db:db7-new-instance",
        "IAMDatabaseAuthenticationEnabled": false,
        "PerformanceInsightsEnabled": false,
        "DeletionProtection": false,
        "AssociatedRoles": []
    }
}
```
For more information, see [Restoring from a DB Snapshot](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_RestoreFromSnapshot.html) in the *Amazon RDS User Guide*.
+  For API details, see [RestoreDbInstanceFromDbSnapshot](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/restore-db-instance-from-db-snapshot.html) in *AWS CLI Command Reference*.

## restore-db-instance-from-s3

<a name="rds_RestoreDbInstanceFromS3_cli_topic"></a>

The following code example shows how to use restore-db-instance-from-s3.

AWS CLI
To restore a DB instance from a backup in Amazon S3
The following restore-db-instance-from-s3 example creates a new DB instance named restored-test-instance from an existing backup in the my-backups S3 bucket.

```
aws rds restore-db-instance-from-s3 \
    --db-instance-identifier {{restored-test-instance}} \
    --allocated-storage {{250}} \
    --db-instance-class {{db.m4.large}} \
    --engine {{mysql}} \
    --{{master}}-username master \
    --master-user-password {{secret99}} \
    --s3-bucket-name {{my-backups}} \
    --s3-ingestion-role-arn {{arn:aws:iam::123456789012:role/my-role}} \
    --source-engine {{mysql}} \
    --source-engine-version {{5.6.27}}
```
Output:
