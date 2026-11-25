---
title: "ElastiCache examples using AWS CLI: create-cache-subnet-group"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elasticache_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use ElastiCache examples using AWS CLI: create-cache-subnet-group."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticache-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticache-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticache-code-examples-5.md
---

# ElastiCache examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elasticache_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use ElastiCache examples using AWS CLI: create-cache-subnet-group.

## create-cache-subnet-group

<a name="elasticache_CreateCacheSubnetGroup_cli_topic"></a>

The following code example shows how to use create-cache-subnet-group.

AWS CLI
To create a cache subnet group
The following create-cache-subnet-group example creates a new cache subnet group.

```
aws elasticache create-cache-subnet-group \
    --cache-subnet-group-name {{"mygroup"}} \
    --cache-subnet-group-description {{"my subnet group"}} \
    --subnet-ids {{"subnet-xxxxec4f"}}
```
Output:

```
{
    "CacheSubnetGroup": {
        "CacheSubnetGroupName": "mygroup",
        "CacheSubnetGroupDescription": "my subnet group",
        "VpcId": "vpc-a3e97cdb",
        "Subnets": [
            {
                "SubnetIdentifier": "subnet-xxxxec4f",
                "SubnetAvailabilityZone": {
                    "Name": "us-west-2d"
                }
            }
        ]
    }
}
```
For more information, see [Creating a subnet group](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/SubnetGroups.Creating.html) in the *Elasticache User Guide*.
+  For API details, see [CreateCacheSubnetGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticache/create-cache-subnet-group.html) in *AWS CLI Command Reference*.

## create-global-replication-group

<a name="elasticache_CreateGlobalReplicationGroup_cli_topic"></a>

The following code example shows how to use create-global-replication-group.

AWS CLI
To create a global replication group
The following create-global-replication-group example creates a new global replication group.

```
aws elasticache create-global-replication-group \
    --global-replication-group-id-suffix {{my-global-replication-group}} \
    --primary-replication-group-id {{my-primary-cluster}}
```
Output:

```
{
    "GlobalReplicationGroup": {
        "GlobalReplicationGroupId": "sgaui-my-global-replication-group",
        "GlobalReplicationGroupDescription": " ",
        "Status": "creating",
        "CacheNodeType": "cache.r5.large",
        "Engine": "redis",
        "EngineVersion": "5.0.6",
        "Members": [
            {
                "ReplicationGroupId": "my-primary-cluster",
                "ReplicationGroupRegion": "us-west-2",
                "Role": "PRIMARY",
                "AutomaticFailover": "enabled",
                "Status": "associating"
            }
        ],
        "ClusterEnabled": true,
        "GlobalNodeGroups": [
            {
                "GlobalNodeGroupId": "sgaui-my-global-replication-group-0001",
                "Slots": "0-16383"
            }
        ],
        "AuthTokenEnabled": false,
        "TransitEncryptionEnabled": false,
        "AtRestEncryptionEnabled": false
    }
}
```
For more information, see [Replication across AWS Regions using global datastores](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Redis-Global-Datastore.html) in the *Amazon ElastiCache User Guide*.
+  For API details, see [CreateGlobalReplicationGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticache/create-global-replication-group.html) in *AWS CLI Command Reference*.

## create-replication-group

<a name="elasticache_CreateReplicationGroup_cli_topic"></a>

The following code example shows how to use create-replication-group.

AWS CLI
To create a replication group
The following create-replication-group example creates a Valkey (cluster mode disabled) replication group with in-transit encryption enabled. This operation is valid for Valkey and Redis OSS. For Valkey, you must specify --transit-encryption-enabled or --no-transit-encryption-enabled.

```
aws elasticache create-replication-group \
    --replication-group-id {{"mygroup"}} \
    --replication-group-description {{"my group"}} \
    --engine {{"valkey"}} \
    --cache-node-type {{"cache.m7g.large"}} \
    --transit-encryption-enabled
```
Output:
