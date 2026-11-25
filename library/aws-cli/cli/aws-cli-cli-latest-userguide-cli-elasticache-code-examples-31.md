---
title: "ElastiCache examples using AWS CLI: modify-global-replication-group"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elasticache_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use ElastiCache examples using AWS CLI: modify-global-replication-group."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticache-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticache-code-examples-30.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticache-code-examples-32.md
---

# ElastiCache examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elasticache_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use ElastiCache examples using AWS CLI: modify-global-replication-group.

## modify-global-replication-group

<a name="elasticache_ModifyGlobalReplicationGroup_cli_topic"></a>

The following code example shows how to use modify-global-replication-group.

AWS CLI
To modify a global replication group
The following modify-global-replication-group example modifies the properties of a global replication group, in this case disabling automatic failover, using the Redis engine.

```
aws elasticache modify-global-replication-group \
    --global-replication-group-id {{sgaui-pat-group}} \
    --apply-immediately \
    --no-automatic-failover-enabled
```
Output:

```
{
    "GlobalReplicationGroup": {
        "GlobalReplicationGroupId": "sgaui-test-group",
        "GlobalReplicationGroupDescription": " ",
        "Status": "modifying",
        "CacheNodeType": "cache.r5.large",
        "Engine": "redis",
        "EngineVersion": "5.0.6",
        "ClusterEnabled": false,
        "AuthTokenEnabled": false,
        "TransitEncryptionEnabled": false,
        "AtRestEncryptionEnabled": false
    }
}
```
For more information, see [Replication Across AWS Regions Using Global Datastore](https://docs.aws.amazon.com/AmazonElastiCache/latest/red-ug/Redis-Global-Datastore.html) in the *Elasticache User Guide*.
+  For API details, see [ModifyGlobalReplicationGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticache/modify-global-replication-group.html) in *AWS CLI Command Reference*.

## modify-replication-group-shard-configuration

<a name="elasticache_ModifyReplicationGroupShardConfiguration_cli_topic"></a>

The following code example shows how to use modify-replication-group-shard-configuration.

AWS CLI
To modify a replication group shard configuration
The following modify-replication-group-shard-configuration example decreases the node group count using the Redis engine.

```
aws elasticache modify-replication-group-shard-configuration \
    --replication-group-id {{mycluster}} \
    --node-group-count {{3}} \
    --apply-immediately \
    --node-groups-to-remove {{0002}}
```
Output:
