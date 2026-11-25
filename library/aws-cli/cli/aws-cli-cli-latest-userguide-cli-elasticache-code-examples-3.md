---
title: "ElastiCache examples using AWS CLI: create-cache-cluster"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elasticache_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use ElastiCache examples using AWS CLI: create-cache-cluster."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticache-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticache-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticache-code-examples-4.md
---

# ElastiCache examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elasticache_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use ElastiCache examples using AWS CLI: create-cache-cluster.

## create-cache-cluster

<a name="elasticache_CreateCacheCluster_cli_topic"></a>

The following code example shows how to use create-cache-cluster.

AWS CLI
To create a cache cluster
The following create-cache-cluster example creates a cache cluster using the Redis engine. create-cache-cluster supports the Memcached and Redis OSS engines. To create a Valkey cluster, use create-replication-group.

```
aws elasticache create-cache-cluster \
    --cache-cluster-id {{"cluster-test"}} \
    --engine {{redis}} \
    --cache-node-type {{cache.m5.large}} \
    --num-cache-nodes {{1}}
```
Output:

```
{
    "CacheCluster": {
        "CacheClusterId": "cluster-test",
        "ClientDownloadLandingPage": "https://console.aws.amazon.com/elasticache/home#client-download:",
        "CacheNodeType": "cache.m5.large",
        "Engine": "redis",
        "EngineVersion": "5.0.5",
        "CacheClusterStatus": "creating",
        "NumCacheNodes": 1,
        "PreferredMaintenanceWindow": "sat:13:00-sat:14:00",
        "PendingModifiedValues": {},
        "CacheSecurityGroups": [],
        "CacheParameterGroup": {
            "CacheParameterGroupName": "default.redis5.0",
            "ParameterApplyStatus": "in-sync",
            "CacheNodeIdsToReboot": []
        },
        "CacheSubnetGroupName": "default",
        "AutoMinorVersionUpgrade": true,
        "SnapshotRetentionLimit": 0,
        "SnapshotWindow": "06:30-07:30",
        "TransitEncryptionEnabled": false,
        "AtRestEncryptionEnabled": false
    }
}
```
For more information, see [Creating a cluster for Valkey or Redis OSS](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Clusters.Create.html) in the *Amazon ElastiCache User Guide*.
+  For API details, see [CreateCacheCluster](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticache/create-cache-cluster.html) in *AWS CLI Command Reference*.

## create-cache-parameter-group

<a name="elasticache_CreateCacheParameterGroup_cli_topic"></a>

The following code example shows how to use create-cache-parameter-group.

AWS CLI
To create a cache parameter group
The following create-cache-parameter-group example creates a new Amazon ElastiCache cache parameter group.

```
aws elasticache create-cache-parameter-group \
    --cache-parameter-group-family {{"redis5.0"}} \
    --cache-parameter-group-name {{"mygroup"}} \
    --description {{"mygroup"}}
```
Output:

```
{
    "CacheParameterGroup": {
        "CacheParameterGroupName": "mygroup",
        "CacheParameterGroupFamily": "redis5.0",
        "Description": "my group"
    }
}
```
For more information, see [Creating a Parameter Group](https://docs.aws.amazon.com/AmazonElastiCache/latest/red-ug/ParameterGroups.Creating.html) in the *Elasticache User Guide*.
+  For API details, see [CreateCacheParameterGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticache/create-cache-parameter-group.html) in *AWS CLI Command Reference*.
