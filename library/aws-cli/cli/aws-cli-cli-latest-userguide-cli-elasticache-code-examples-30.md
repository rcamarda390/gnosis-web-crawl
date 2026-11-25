---
title: "ElastiCache examples using AWS CLI: modify-cache-cluster"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elasticache_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use ElastiCache examples using AWS CLI: modify-cache-cluster."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticache-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticache-code-examples-29.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticache-code-examples-31.md
---

# ElastiCache examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elasticache_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use ElastiCache examples using AWS CLI: modify-cache-cluster.

## modify-cache-cluster

<a name="elasticache_ModifyCacheCluster_cli_topic"></a>

The following code example shows how to use modify-cache-cluster.

AWS CLI
To modify cache clusters
The following modify-cache-cluster example modifies the settings for the specified cluster.

```
aws elasticache modify-cache-cluster \
    --cache-cluster-id {{"my-cluster"}} \
    --num-cache-nodes {{1}}
```
Output:

```
{
    "CacheCluster": {
        "CacheClusterId": "my-cluster",
        "ClientDownloadLandingPage": "https://console.aws.amazon.com/elasticache/home#client-download:",
        "CacheNodeType": "cache.m5.large",
        "Engine": "redis",
        "EngineVersion": "5.0.5",
        "CacheClusterStatus": "available",
        "NumCacheNodes": 1,
        "PreferredAvailabilityZone": "us-west-2c",
        "CacheClusterCreateTime": "2019-12-04T18:24:56.652Z",
        "PreferredMaintenanceWindow": "sat:10:00-sat:11:00",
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
        "SnapshotWindow": "07:00-08:00",
        "TransitEncryptionEnabled": false,
        "AtRestEncryptionEnabled": false
    }
}
```
For more information, see [Modifying an ElastiCache Cluster](https://docs.aws.amazon.com/AmazonElastiCache/latest/red-ug/Clusters.Modify.html) in the *Elasticache User Guide*.
+  For API details, see [ModifyCacheCluster](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticache/modify-cache-cluster.html) in *AWS CLI Command Reference*.

## modify-cache-parameter-group

<a name="elasticache_ModifyCacheParameterGroup_cli_topic"></a>

The following code example shows how to use modify-cache-parameter-group.

AWS CLI
To modify a cache parameter group
The following modify-cache-parameter-group example modifies the parameters of the specified cache parameter group.

```
aws elasticache modify-cache-parameter-group \
    --cache-parameter-group-name {{"mygroup"}} \
    --parameter-name-values {{"ParameterName=activedefrag, ParameterValue=no"}}
```
Output:

```
{
    "CacheParameterGroupName": "mygroup"
}
```
For more information, see [Modifying a Parameter Group](https://docs.aws.amazon.com/AmazonElastiCache/latest/red-ug/ParameterGroups.Modifying.html) in the *Elasticache User Guide*.
+  For API details, see [ModifyCacheParameterGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticache/modify-cache-parameter-group.html) in *AWS CLI Command Reference*.

## modify-cache-subnet-group

<a name="elasticache_ModifyCacheSubnetGroup_cli_topic"></a>

The following code example shows how to use modify-cache-subnet-group.

AWS CLI
To modify a cache subnet group
The following modify-cache-subnet-group example modifies the specified cache subnet group.

```
aws elasticache modify-cache-subnet-group \
    --cache-subnet-group-name {{kxkxk}} \
    --cache-subnet-group-description {{"mygroup"}}
```
Output:

```
{
    "CacheSubnetGroup": {
        "CacheSubnetGroupName": "kxkxk",
        "CacheSubnetGroupDescription": "mygroup",
        "VpcId": "vpc-xxxxcdb",
        "Subnets": [
            {
                "SubnetIdentifier": "subnet-xxxxbff",
                "SubnetAvailabilityZone": {
                    "Name": "us-west-2a"
                }
            }
        ]
    }
}
```
For more information, see [Modifying a Subnet Group](https://docs.aws.amazon.com/AmazonElastiCache/latest/red-ug/SubnetGroups.Modifying.html) in the *Elasticache User Guide*.
+  For API details, see [ModifyCacheSubnetGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticache/modify-cache-subnet-group.html) in *AWS CLI Command Reference*.
