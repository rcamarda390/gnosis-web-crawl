---
title: "ElastiCache examples using AWS CLI: describe-engine-default-parameters (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elasticache_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use ElastiCache examples using AWS CLI: describe-engine-default-parameters (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticache-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticache-code-examples-18.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticache-code-examples-20.md
---

# ElastiCache examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elasticache_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use ElastiCache examples using AWS CLI: describe-engine-default-parameters (cont. 2).

## describe-engine-default-parameters (cont. 2)

For more information, see [Engine specific parameters](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/ParameterGroups.Engine.html) in the *Amazon ElastiCache User Guide*.
+  For API details, see [DescribeEngineDefaultParameters](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticache/describe-engine-default-parameters.html) in *AWS CLI Command Reference*.

## describe-events

<a name="elasticache_DescribeEvents_cli_topic"></a>

The following code example shows how to use describe-events.

AWS CLI
To describe events of a replication group
The following describe-events example returns a list of events for a replication group.

```
aws elasticache describe-events \
    --source-identifier {{test-cluster}} \
    --source-type {{replication-group}}
```
Output:

```
{
    "Events": [
        {
            "SourceIdentifier": "test-cluster",
            "SourceType": "replication-group",
            "Message": "Automatic failover has been turned on for replication group test-cluster",
            "Date": "2020-03-18T23:51:34.457Z"
        },
        {
            "SourceIdentifier": "test-cluster",
            "SourceType": "replication-group",
            "Message": "Replication group test-cluster created",
            "Date": "2020-03-18T23:50:31.378Z"
        }
    ]
}
```
For more information, see [Monitoring Events](https://docs.aws.amazon.com/AmazonElastiCache/latest/red-ug/ECEvents.html) in the *Elasticache User Guide*.
+  For API details, see [DescribeEvents](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticache/describe-events.html) in *AWS CLI Command Reference*.

## describe-global-replication-groups

<a name="elasticache_DescribeGlobalReplicationGroups_cli_topic"></a>

The following code example shows how to use describe-global-replication-groups.

AWS CLI
To describe global replication groups
The following describe-global-replication-groups example returns details of a Global datastore.

```
aws elasticache describe-global-replication-groups \
    --global-replication-group-id {{my-grg}}
```
Output:

```
{
    "GlobalReplicationGroups": [
        {
            "GlobalReplicationGroupId": "my-grg",
            "GlobalReplicationGroupDescription": "my-grg",
            "Status": "creating",
            "CacheNodeType": "cache.r5.large",
            "Engine": "redis",
            "EngineVersion": "5.0.6",
            "ClusterEnabled": false,
            "AuthTokenEnabled": false,
            "TransitEncryptionEnabled": false,
            "AtRestEncryptionEnabled": false
        }
    ]
}
```
For more information, see [Replication Across AWS Regions Using Global Datastore](https://docs.aws.amazon.com/AmazonElastiCache/latest/red-ug/Redis-Global-Datastore.html) in the *Elasticache User Guide*.
+  For API details, see [DescribeGlobalReplicationGroups](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticache/describe-global-replication-groups.html) in *AWS CLI Command Reference*.

## describe-replication-groups

<a name="elasticache_DescribeReplicationGroups_cli_topic"></a>

The following code example shows how to use describe-replication-groups.

AWS CLI
To return a list of replication group details
The following describe-replication-groups example returns the replication groups.

```
aws elasticache describe-replication-groups
```
Output:
