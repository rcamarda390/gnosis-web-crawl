---
title: "ElastiCache examples using AWS CLI: disassociate-global-replication-group"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elasticache_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use ElastiCache examples using AWS CLI: disassociate-global-replication-group."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticache-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticache-code-examples-25.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticache-code-examples-27.md
---

# ElastiCache examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elasticache_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use ElastiCache examples using AWS CLI: disassociate-global-replication-group.

## disassociate-global-replication-group

<a name="elasticache_DisassociateGlobalReplicationGroup_cli_topic"></a>

The following code example shows how to use disassociate-global-replication-group.

AWS CLI
To diassociate a secondary cluster from a global replication group
The following disassociate-global-replication-group example removes a secondary cluster from a Global datastore.

```
aws elasticache disassociate-global-replication-group \
    --global-replication-group-id {{my-grg}} \
    --replication-group-id {{my-cluster-grg-secondary}} \
    --replication-group-region {{us-east-1}}
```
Output:

```
{
    "GlobalReplicationGroup": {
        "GlobalReplicationGroupId": "my-grg",
        "GlobalReplicationGroupDescription": "my-grg",
        "Status": "modifying",
        "CacheNodeType": "cache.r5.large",
        "Engine": "redis",
        "EngineVersion": "5.0.6",
        "Members": [
            {
                "ReplicationGroupId": "my-cluster-grg-secondary",
                "ReplicationGroupRegion": "us-east-1",
                "Role": "SECONDARY",
                "AutomaticFailover": "enabled",
                "Status": "associated"
            },
            {
                "ReplicationGroupId": "my-cluster-grg",
                "ReplicationGroupRegion": "us-west-2",
                "Role": "PRIMARY",
                "AutomaticFailover": "enabled",
                "Status": "associated"
            }
        ],
        "ClusterEnabled": false,
        "AuthTokenEnabled": false,
        "TransitEncryptionEnabled": false,
        "AtRestEncryptionEnabled": false
    }
}
```
For more information, see [Replication Across AWS Regions Using Global Datastore](https://docs.aws.amazon.com/AmazonElastiCache/latest/red-ug/Redis-Global-Datastore.html) in the *Elasticache User Guide*.
+  For API details, see [DisassociateGlobalReplicationGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticache/disassociate-global-replication-group.html) in *AWS CLI Command Reference*.

## increase-node-groups-in-global-replication-group

<a name="elasticache_IncreaseNodeGroupsInGlobalReplicationGroup_cli_topic"></a>

The following code example shows how to use increase-node-groups-in-global-replication-group.

AWS CLI
To increase the number of node groups in a global replication group
The following increase-node-groups-in-global-replication-group example increases the node group count using the Redis engine.

```
aws elasticache increase-node-groups-in-global-replication-group \
    --global-replication-group-id {{sgaui-pat-test-4}} \
    --node-group-count {{6}} \
    --apply-immediately
```
Output:
