---
title: "Amazon RDS examples using AWS CLI: reboot-db-cluster"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon RDS examples using AWS CLI: reboot-db-cluster."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-83.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-85.md
---

# Amazon RDS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon RDS examples using AWS CLI: reboot-db-cluster.

## reboot-db-cluster

<a name="rds_RebootDbCluster_cli_topic"></a>

The following code example shows how to use reboot-db-cluster.

AWS CLI
To reboot a Multi-AZ DB cluster
The following reboot-db-cluster example reboots all the DB instances in the specified Multi-AZ DB cluster. Use this operation only for a non-Aurora Multi-AZ DB cluster.

```
aws rds reboot-db-cluster \
    --db-cluster-identifier {{test-pg-multiaz-cluster}}
```
Output:

```
{
    "DBCluster": {
        "AllocatedStorage": 20,
        "AvailabilityZones": [
            "us-west-2b",
            "us-west-2c",
            "us-west-2d"
        ],
        "BackupRetentionPeriod": 7,
        "DBClusterIdentifier": "test-pg-multiaz-cluster",
        "DBClusterParameterGroup": "default.postgres17",
        "DBSubnetGroup": "default",
        "Status": "available",
        "Endpoint": "test-pg-multiaz-cluster.cluster-cnpexample.us-west-2.rds.amazonaws.com",
        "ReaderEndpoint": "test-pg-multiaz-cluster.cluster-ro-cnpexample.us-west-2.rds.amazonaws.com",
        "MultiAZ": true,
        "Engine": "postgres",
        "EngineVersion": "17.5"
    }
}
```
For more information, see [Rebooting a Multi-AZ DB cluster and reader DB instances for Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/multi-az-db-clusters-concepts-rebooting.html) in the *Amazon RDS User Guide*.
+  For API details, see [RebootDbCluster](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/reboot-db-cluster.html) in *AWS CLI Command Reference*.

## reboot-db-instance

<a name="rds_RebootDBInstance_cli_topic"></a>

The following code example shows how to use reboot-db-instance.

AWS CLI
To reboot a DB instance
The following reboot-db-instance example starts a reboot of the specified DB instance.

```
aws rds reboot-db-instance \
    --db-instance-identifier {{test-mysql-instance}}
```
Output:

```
{
    "DBInstance": {
        "DBInstanceIdentifier": "test-mysql-instance",
        "DBInstanceClass": "db.t3.micro",
        "Engine": "mysql",
        "DBInstanceStatus": "rebooting",
        "MasterUsername": "admin",
        "Endpoint": {
            "Address": "test-mysql-instance.############.us-west-2.rds.amazonaws.com",
            "Port": 3306,
            "HostedZoneId": "Z1PVIF0EXAMPLE"
        }
    }
}
```
For more information, see [Rebooting a DB Instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_RebootInstance.html) in the *Amazon RDS User Guide*.
+  For API details, see [RebootDBInstance](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/reboot-db-instance.html) in *AWS CLI Command Reference*.

## reboot-db-shard-group

<a name="rds_RebootDbShardGroup_cli_topic"></a>

The following code example shows how to use reboot-db-shard-group.

AWS CLI
To reboot a DB shard group
The following reboot-db-shard-group example reboots a DB shard group. To follow the progress of the reboot, use the describe-db-shard-groups command.

```
aws rds reboot-db-shard-group \
    --db-shard-group-identifier {{my-db-shard-group}}
```
Output:

```
{
    "DBShardGroupResourceId": "shardgroup-a6e3a0226aa243e2ac6c7a1234567890",
    "DBShardGroupIdentifier": "my-db-shard-group",
    "DBClusterIdentifier": "my-sv2-cluster",
    "MaxACU": 1000.0,
    "ComputeRedundancy": 0,
    "Status": "available",
    "PubliclyAccessible": false,
    "Endpoint": "my-sv2-cluster.limitless-cekycexample.us-west-2.rds.amazonaws.com"
}
```
For more information, see [Rebooting an Amazon Aurora DB cluster or Amazon Aurora DB instance](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_RebootCluster.html) in the *Amazon Aurora User Guide*.
+  For API details, see [RebootDbShardGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/reboot-db-shard-group.html) in *AWS CLI Command Reference*.
