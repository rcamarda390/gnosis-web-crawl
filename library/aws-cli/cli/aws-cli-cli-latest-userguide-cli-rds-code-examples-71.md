---
title: "Amazon RDS examples using AWS CLI: failover-db-cluster"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon RDS examples using AWS CLI: failover-db-cluster."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-70.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-72.md
---

# Amazon RDS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon RDS examples using AWS CLI: failover-db-cluster.

## failover-db-cluster

<a name="rds_FailoverDbCluster_cli_topic"></a>

The following code example shows how to use failover-db-cluster.

AWS CLI
To force a failover for a DB cluster
The following failover-db-cluster example promotes the specified Aurora Replica to be the primary DB instance, or writer, of the DB cluster.

```
aws rds failover-db-cluster \
    --db-cluster-identifier {{test-aurora-cluster-failover}} \
    --target-db-instance-identifier {{test-aurora-cluster-failover-instance-1-reader}}
```
Output:

```
{
    "DBCluster": {
        "AllocatedStorage": 1,
        "AvailabilityZones": [
            "us-west-2d",
            "us-west-2c",
            "us-west-2a"
        ],
        "BackupRetentionPeriod": 7,
        "DBClusterIdentifier": "test-aurora-cluster-failover",
        "DBClusterParameterGroup": "default.aurora-postgresql17",
        "DBSubnetGroup": "default",
        "Status": "available",
        "Endpoint": "test-aurora-cluster-failover.cluster-cnpexample.us-west-2.rds.amazonaws.com",
        "ReaderEndpoint": "test-aurora-cluster-failover.cluster-ro-cnpexample.us-west-2.rds.amazonaws.com",
        "MultiAZ": true,
        "Engine": "aurora-postgresql",
        "EngineVersion": "17.7",
        "Port": 5432,
        "MasterUsername": "postgres"
    }
}
```
For more information, see [Failing over an Amazon Aurora DB cluster](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-failover.html) in the *Amazon Aurora User Guide*.
+  For API details, see [FailoverDbCluster](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/failover-db-cluster.html) in *AWS CLI Command Reference*.

## failover-global-cluster

<a name="rds_FailoverGlobalCluster_cli_topic"></a>

The following code example shows how to use failover-global-cluster.

AWS CLI
To fail over a global database
The following failover-global-cluster example promotes the specified secondary cluster to be the primary cluster of the global database. Run this command in the Region that hosts the secondary cluster that you're promoting.

```
aws rds failover-global-cluster \
    --region {{us-east-2}} \
    --global-cluster-identifier {{global-database}} \
    --target-db-cluster-identifier {{arn:aws:rds:us-east-2:123456789012:cluster:secondary-cluster}} \
    --allow-data-loss
```
Output:
