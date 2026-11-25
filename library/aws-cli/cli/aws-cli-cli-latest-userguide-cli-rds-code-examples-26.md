---
title: "Amazon RDS examples using AWS CLI: delete-db-cluster-automated-backup (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon RDS examples using AWS CLI: delete-db-cluster-automated-backup (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-25.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-27.md
---

# Amazon RDS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon RDS examples using AWS CLI: delete-db-cluster-automated-backup (cont. 1).

## delete-db-cluster-automated-backup (cont. 1)

```
{
    "DBClusterAutomatedBackup": {
        "Engine": "aurora-postgresql",
        "DBClusterAutomatedBackupsArn": "arn:aws:rds:us-west-2:123456789012:cluster-auto-backup:cab-abcd1234efgh5678ijkl90mnopqrst5678uvwx1234yzab56cdef7890abcd1234",
        "DBClusterIdentifier": "test-aurora-cluster",
        "RestoreWindow": {},
        "MasterUsername": "postgres",
        "DbClusterResourceId": "cluster-ABCD1234EFGH5678IJKL90MNOP",
        "Region": "us-west-2",
        "Status": "deleted",
        "IAMDatabaseAuthenticationEnabled": false,
        "ClusterCreateTime": "2026-09-12T11:38:04+00:00",
        "StorageEncrypted": true,
        "StorageEncryptionType": "sse-kms",
        "AllocatedStorage": 1,
        "EngineVersion": "17.7",
        "DBClusterArn": "arn:aws:rds:us-west-2:123456789012:cluster:test-aurora-cluster",
        "BackupRetentionPeriod": 7,
        "PreferredBackupWindow": "04:30-05:00",
        "EngineMode": "provisioned",
        "AvailabilityZones": [
            "us-west-2b",
            "us-west-2d",
            "us-west-2c"
        ],
        "Port": 5432,
        "KmsKeyId": "arn:aws:kms:us-west-2:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "TagList": []
    }
}
```
For more information, see [Deleting retained automated backups for Amazon Aurora](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Managing.Backups.Retaining.Deleting.html) in the *Amazon Aurora User Guide*.
+  For API details, see [DeleteDbClusterAutomatedBackup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/delete-db-cluster-automated-backup.html) in *AWS CLI Command Reference*.

## delete-db-cluster-endpoint

<a name="rds_DeleteDbClusterEndpoint_cli_topic"></a>

The following code example shows how to use delete-db-cluster-endpoint.

AWS CLI
To delete a custom DB cluster endpoint
The following delete-db-cluster-endpoint example deletes the specified custom DB cluster endpoint.

```
aws rds delete-db-cluster-endpoint \
    --db-cluster-endpoint-identifier {{mycustomendpoint}}
```
Output:

```
{
    "DBClusterEndpointIdentifier": "mycustomendpoint",
    "DBClusterIdentifier": "mydbcluster",
    "DBClusterEndpointResourceIdentifier": "cluster-endpoint-ANPAJ4AE5446DAEXAMPLE",
    "Endpoint": "mycustomendpoint.cluster-custom-cnpexample.us-west-2.rds.amazonaws.com",
    "Status": "deleting",
    "EndpointType": "CUSTOM",
    "CustomEndpointType": "READER",
    "StaticMembers": [
        "dbinstance1",
        "dbinstance2",
        "dbinstance3"
    ],
    "ExcludedMembers": [],
    "DBClusterEndpointArn": "arn:aws:rds:us-west-2:123456789012:cluster-endpoint:mycustomendpoint"
}
```
For more information, see [Amazon Aurora Connection Management](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Overview.Endpoints.html) in the *Amazon Aurora User Guide*.
+  For API details, see [DeleteDbClusterEndpoint](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/delete-db-cluster-endpoint.html) in *AWS CLI Command Reference*.

## delete-db-cluster-parameter-group

<a name="rds_DeleteDbClusterParameterGroup_cli_topic"></a>

The following code example shows how to use delete-db-cluster-parameter-group.

AWS CLI
To delete a DB cluster parameter group
The following delete-db-cluster-parameter-group example deletes the specified DB cluster parameter group.

```
aws rds delete-db-cluster-parameter-group \
    --db-cluster-parameter-group-name {{mydbclusterparametergroup}}
```
This command produces no output.
For more information, see [Working with DB Parameter Groups and DB Cluster Parameter Groups](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_WorkingWithParamGroups.html) in the *Amazon Aurora User Guide*.
+  For API details, see [DeleteDbClusterParameterGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/delete-db-cluster-parameter-group.html) in *AWS CLI Command Reference*.
