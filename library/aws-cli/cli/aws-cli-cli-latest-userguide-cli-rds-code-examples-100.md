---
title: "Amazon RDS examples using AWS CLI: switchover-global-cluster (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon RDS examples using AWS CLI: switchover-global-cluster (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-99.md
---

# Amazon RDS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon RDS examples using AWS CLI: switchover-global-cluster (cont. 1).

## switchover-global-cluster (cont. 1)

```
{
    "GlobalCluster": {
        "GlobalClusterIdentifier": "global-database",
        "GlobalClusterResourceId": "cluster-f0e523bfe07aabb",
        "GlobalClusterArn": "arn:aws:rds::123456789012:global-cluster:global-database",
        "Status": "switching-over",
        "Engine": "aurora-postgresql",
        "EngineVersion": "17.7",
        "EngineLifecycleSupport": "open-source-rds-extended-support-disabled",
        "StorageEncrypted": true,
        "StorageEncryptionType": "sse-kms",
        "DeletionProtection": false,
        "GlobalClusterMembers": [
            {
                "DBClusterArn": "arn:aws:rds:us-east-1:123456789012:cluster:primary-cluster",
                "Readers": [
                    "arn:aws:rds:us-east-2:123456789012:cluster:secondary-cluster"
                ],
                "IsWriter": true,
                "SynchronizationStatus": "connected"
            },
            {
                "DBClusterArn": "arn:aws:rds:us-east-2:123456789012:cluster:secondary-cluster",
                "Readers": [],
                "IsWriter": false,
                "GlobalWriteForwardingStatus": "disabled",
                "SynchronizationStatus": "connected"
            }
        ],
        "Endpoint": "global-database.global-cnpexample.global.rds.amazonaws.com",
        "FailoverState": {
            "Status": "pending",
            "FromDbClusterArn": "arn:aws:rds:us-east-1:123456789012:cluster:primary-cluster",
            "ToDbClusterArn": "arn:aws:rds:us-east-2:123456789012:cluster:secondary-cluster",
            "IsDataLossAllowed": false
        },
        "TagList": []
    }
}
```
For more information, see [Using switchover or failover in Amazon Aurora Global Database](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-global-database-disaster-recovery.html) in the *Amazon Aurora User Guide*.

## switchover-global-cluster (cont. 2)

+  For API details, see [SwitchoverGlobalCluster](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/switchover-global-cluster.html) in *AWS CLI Command Reference*.

## switchover-read-replica

<a name="rds_SwitchoverReadReplica_cli_topic"></a>

The following code example shows how to use switchover-read-replica.

AWS CLI
To switch over a read replica
The following switchover-read-replica example promotes the specified Oracle read replica to be the new primary database. Specify the identifier of the read replica that you're promoting.

```
aws rds switchover-read-replica \
    --db-instance-identifier {{rds-oracle-reader}}
```
Output:

```
{
    "DBInstance": {
        "DBInstanceIdentifier": "rds-oracle-reader",
        "DBInstanceStatus": "available",
        "Engine": "oracle-ee",
        "ReadReplicaSourceDBInstanceIdentifier": "rds-oracle-testdb",
        "ReplicaMode": "open-read-only",
        "StatusInfos": [
            {
                "StatusType": "read replication",
                "Normal": true,
                "Status": "replicating"
            }
        ],
        "DBInstanceArn": "arn:aws:rds:us-west-2:123456789012:db:rds-oracle-reader"
    }
}
```
For more information, see [Initiating the Oracle Data Guard switchover](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/oracle-switchover.initiating.html) in the *Amazon RDS User Guide*.
+  For API details, see [SwitchoverReadReplica](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/switchover-read-replica.html) in *AWS CLI Command Reference*.
