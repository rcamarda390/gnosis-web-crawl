---
title: "ElastiCache examples using AWS CLI: create-snapshot"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elasticache_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use ElastiCache examples using AWS CLI: create-snapshot."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticache-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticache-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticache-code-examples-7.md
---

# ElastiCache examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elasticache_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use ElastiCache examples using AWS CLI: create-snapshot.

## create-snapshot

<a name="elasticache_CreateSnapshot_cli_topic"></a>

The following code example shows how to use create-snapshot.

AWS CLI
To create a snapshot
The following create-snapshot example creates a snapshot using the Redis engine.

```
aws elasticache create-snapshot \
    --snapshot-name {{mysnapshot}} \
    --cache-cluster-id {{cluster-test}}
```
Output:

```
{
    "Snapshot": {
        "SnapshotName": "mysnapshot",
        "CacheClusterId": "cluster-test",
        "SnapshotStatus": "creating",
        "SnapshotSource": "manual",
        "CacheNodeType": "cache.m5.large",
        "Engine": "redis",
        "EngineVersion": "5.0.5",
        "NumCacheNodes": 1,
        "PreferredAvailabilityZone": "us-west-2b",
        "CacheClusterCreateTime": "2020-03-19T03:12:01.483Z",
        "PreferredMaintenanceWindow": "sat:13:00-sat:14:00",
        "Port": 6379,
        "CacheParameterGroupName": "default.redis5.0",
        "CacheSubnetGroupName": "default",
        "VpcId": "vpc-a3e97cdb",
        "AutoMinorVersionUpgrade": true,
        "SnapshotRetentionLimit": 0,
        "SnapshotWindow": "06:30-07:30",
        "NodeSnapshots": [
            {
                "CacheNodeId": "0001",
                "CacheSize": "",
                "CacheNodeCreateTime": "2020-03-19T03:12:01.483Z"
            }
        ]
    }
}
```
For more information, see [Backup and Restore for ElastiCache for Redis](https://docs.aws.amazon.com/AmazonElastiCache/latest/red-ug/backups.html) in the *Elasticache User Guide*.
+  For API details, see [CreateSnapshot](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticache/create-snapshot.html) in *AWS CLI Command Reference*.

## create-user-group

<a name="elasticache_CreateUserGroup_cli_topic"></a>

The following code example shows how to use create-user-group.

AWS CLI
To create a user group
The following create-user-group example creates a new user group.

```
aws elasticache create-user-group \
    --user-group-id {{myusergroup}} \
    --engine {{redis}} \
    --user-ids {{default}}
```
Output:

```
{
    "UserGroupId": "myusergroup",
    "Status": "creating",
    "Engine": "redis",
    "UserIds": [
        "default"
    ],
    "ReplicationGroups": [],
    "ARN": "arn:aws:elasticache:us-west-2:xxxxxxxxxx52:usergroup:myusergroup"
}
```
For more information, see [Authenticating Users with Role-Based Access Control (RBAC)](https://docs.aws.amazon.com/AmazonElastiCache/latest/red-ug/Clusters.RBAC.html) in the *Elasticache User Guide*.
+  For API details, see [CreateUserGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticache/create-user-group.html) in *AWS CLI Command Reference*.

## create-user

<a name="elasticache_CreateUser_cli_topic"></a>

The following code example shows how to use create-user.

AWS CLI
To create a user
The following create-user example creates a new user.

```
aws elasticache create-user \
    --user-id {{user1}} \
    --user-name {{myUser}} \
    --passwords {{mYnuUzrpAxXw2rdzx}} \
    --engine {{redis}} \
    --access-string {{"on ~app::* -@all +@read"}}
```
Output:

```
{
    "UserId": "user2",
    "UserName": "myUser",
    "Status": "active",
    "Engine": "redis",
    "AccessString": "on ~app::* -@all +@read +@hash +@bitmap +@geo -setbit -bitfield -hset -hsetnx -hmset -hincrby -hincrbyfloat -hdel -bitop -geoadd -georadius -georadiusbymember",
    "UserGroupIds": [],
    "Authentication": {
        "Type": "password",
        "PasswordCount": 1
    },
    "ARN": "arn:aws:elasticache:us-west-2:xxxxxxxxxx52:user:user2"
}
```
For more information, see [Authenticating Users with Role-Based Access Control (RBAC)](https://docs.aws.amazon.com/AmazonElastiCache/latest/red-ug/Clusters.RBAC.html) in the *Elasticache User Guide*.
+  For API details, see [CreateUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticache/create-user.html) in *AWS CLI Command Reference*.
