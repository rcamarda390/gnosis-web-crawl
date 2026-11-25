---
title: "ElastiCache examples using AWS CLI: create-replication-group (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elasticache_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use ElastiCache examples using AWS CLI: create-replication-group (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticache-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticache-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticache-code-examples-6.md
---

# ElastiCache examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elasticache_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use ElastiCache examples using AWS CLI: create-replication-group (cont. 1).

## create-replication-group (cont. 1)

```
{
    "ReplicationGroup": {
        "ReplicationGroupId": "mygroup",
        "Description": "my group",
        "GlobalReplicationGroupInfo": {},
        "Status": "creating",
        "PendingModifiedValues": {},
        "MemberClusters": [
            "mygroup-001"
        ],
        "AutomaticFailover": "disabled",
        "MultiAZ": "disabled",
        "SnapshotRetentionLimit": 0,
        "SnapshotWindow": "09:30-10:30",
        "ClusterEnabled": false,
        "CacheNodeType": "cache.m7g.large",
        "TransitEncryptionEnabled": true,
        "AtRestEncryptionEnabled": true,
        "ARN": "arn:aws:elasticache:us-west-2:123456789012:replicationgroup:mygroup",
        "LogDeliveryConfigurations": [],
        "ReplicationGroupCreateTime": "2026-10-26T14:21:45.460000+00:00",
        "DataTiering": "disabled",
        "AutoMinorVersionUpgrade": true,
        "NetworkType": "ipv4",
        "IpDiscovery": "ipv4",
        "TransitEncryptionMode": "required",
        "ClusterMode": "disabled",
        "Engine": "valkey"
    }
}
```
For more information, see [Creating a Valkey or Redis OSS replication group](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Replication.CreatingRepGroup.html) in the *Amazon ElastiCache User Guide*.
+  For API details, see [CreateReplicationGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticache/create-replication-group.html) in *AWS CLI Command Reference*.

## create-serverless-cache

<a name="elasticache_CreateServerlessCache_cli_topic"></a>

The following code example shows how to use create-serverless-cache.

AWS CLI
To create a serverless cache
The following create-serverless-cache example creates a Valkey serverless cache using only the required parameters. The example omits --subnet-ids and --security-group-ids, so ElastiCache selects default subnets in your default VPC and uses the default security group of that VPC.

```
aws elasticache create-serverless-cache \
    --serverless-cache-name {{my-serverless-cache}} \
    --engine {{valkey}}
```
Output:

```
{
    "ServerlessCache": {
        "ServerlessCacheName": "my-serverless-cache",
        "Description": " ",
        "CreateTime": "2026-10-26T14:21:19.667000+00:00",
        "Status": "creating",
        "Engine": "valkey",
        "MajorEngineVersion": "9",
        "SecurityGroupIds": [
            "sg-xxxxxxxxxxxxxc560"
        ],
        "ARN": "arn:aws:elasticache:us-west-2:123456789012:serverlesscache:my-serverless-cache",
        "SubnetIds": [
            "subnet-xxxxxxxxxxxxxb4b0",
            "subnet-xxxxxxxxxxxxx2437",
            "subnet-xxxxxxxxxxxxx5198"
        ],
        "SnapshotRetentionLimit": 0,
        "DailySnapshotTime": "08:30"
    }
}
```
For more information, see [Create a Valkey serverless cache in a VPC](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/getting-started-valkey-vpc.html) in the *Amazon ElastiCache User Guide*.
+  For API details, see [CreateServerlessCache](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticache/create-serverless-cache.html) in *AWS CLI Command Reference*.
