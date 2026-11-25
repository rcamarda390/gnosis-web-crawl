---
title: "Amazon RDS examples using AWS CLI: failover-global-cluster (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon RDS examples using AWS CLI: failover-global-cluster (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-71.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-73.md
---

# Amazon RDS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon RDS examples using AWS CLI: failover-global-cluster (cont. 1).

## failover-global-cluster (cont. 1)

```
{
    "GlobalCluster": {
        "GlobalClusterIdentifier": "global-database",
        "GlobalClusterResourceId": "cluster-f0e523bfe07aabb",
        "GlobalClusterArn": "arn:aws:rds::123456789012:global-cluster:global-database",
        "Status": "failing-over",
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
            "IsDataLossAllowed": true
        },
        "TagList": []
    }
}
```
For more information, see [Using switchover or failover in Amazon Aurora Global Database](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-global-database-disaster-recovery.html) in the *Amazon Aurora User Guide*.

## failover-global-cluster (cont. 2)

+  For API details, see [FailoverGlobalCluster](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/failover-global-cluster.html) in *AWS CLI Command Reference*.

## generate-db-auth-token

<a name="rds_GenerateDbAuthToken_cli_topic"></a>

The following code example shows how to use generate-db-auth-token.

AWS CLI
To generate an IAM authentication token
The following generate-db-auth-token example generates IAM authentication token to connect to a database.

```
aws rds generate-db-auth-token \
    --hostname {{mydb.123456789012.us-west-2.rds.amazonaws.com}} \
    --port {{3306}} \
    --region {{us-west-2}} \
    --username {{db_user}}
```
Output:

```
mydb.123456789012.us-west-2.rds.amazonaws.com:3306/?Action=connect&DBUser=db_user&X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=AKIAIEXAMPLE%2Fus-east-1%2Frds-db%2Faws4_request&X-Amz-Date=20210123T011543Z&X-Amz-Expires=900&X-Amz-SignedHeaders=host&X-Amz-Signature=88987EXAMPLE1EXAMPLE2EXAMPLE3EXAMPLE4EXAMPLE5EXAMPLE6
```
For more information, see [Connecting to your DB instance using IAM authentication](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.IAMDBAuth.Connecting.html) in the *Amazon RDS User Guide* and [Connecting to your DB cluster using IAM authentication](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.IAMDBAuth.Connecting.html) in the *Amazon Aurora User Guide*.
+  For API details, see [GenerateDbAuthToken](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/generate-db-auth-token.html) in *AWS CLI Command Reference*.
