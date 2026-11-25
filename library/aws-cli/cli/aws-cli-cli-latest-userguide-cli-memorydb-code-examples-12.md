---
title: "MemoryDB examples using AWS CLI: update-cluster"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_memorydb_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use MemoryDB examples using AWS CLI: update-cluster."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-memorydb-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-memorydb-code-examples-11.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-memorydb-code-examples-13.md
---

# MemoryDB examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_memorydb_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MemoryDB examples using AWS CLI: update-cluster.

## update-cluster

<a name="memorydb_UpdateCluster_cli_topic"></a>

The following code example shows how to use update-cluster.

AWS CLI
To update a cluster
The following update-cluster example updates the parameter group of a cluster to my-parameter-group.

```
aws memorydb update-cluster \
    --cluster-name {{my-cluster}} \
    --parameter-group-name {{my-parameter-group}}
```
Output:

```
{
    "Cluster": {
        "Name": "my-cluster",
        "Status": "available",
        "NumberOfShards": 2,
        "AvailabilityMode": "MultiAZ",
        "ClusterEndpoint": {
            "Address": "clustercfg.my-cluster.llru6f.memorydb.us-west-2.amazonaws.com",
            "Port": 6379
        },
        "NodeType": "db.r6g.large",
        "EngineVersion": "6.2",
        "EnginePatchVersion": "6.2.6",
        "ParameterGroupName": "my-parameter-group",
        "ParameterGroupStatus": "in-sync",
        "SecurityGroups": [
            {
                "SecurityGroupId": "sg-0a143xxxxxc9fae",
                "Status": "active"
            }
        ],
        "SubnetGroupName": "pat-sg",
        "TLSEnabled": true,
        "ARN": "arn:aws:memorydb:us-west-2:491658xxxxxx:cluster/my-cluster",
        "SnapshotRetentionLimit": 0,
        "MaintenanceWindow": "wed:03:00-wed:04:00",
        "SnapshotWindow": "04:30-05:30",
        "ACLName": "my-acl",
        "AutoMinorVersionUpgrade": true
    }
}
```
For more information, see [Modifying a cluster](https://docs.aws.amazon.com/memorydb/latest/devguide/clusters.modify.html) in the *MemoryDB User Guide*.
+  For API details, see [UpdateCluster](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/memorydb/update-cluster.html) in *AWS CLI Command Reference*.

## update-parameter-group

<a name="memorydb_UpdateParameterGroup_cli_topic"></a>

The following code example shows how to use update-parameter-group.

AWS CLI
To update a parameter group
The following update-parameter-group example updates a parameter group.

```
aws memorydb update-parameter-group \
    --parameter-group-name {{my-parameter-group}} \
    --parameter-name-values {{"ParameterName=activedefrag, ParameterValue=no"}}
```
Output:

```
{
    "ParameterGroup": {
        "Name": "my-parameter-group",
        "Family": "memorydb_redis6",
        "Description": "my parameter group",
        "ARN": "arn:aws:memorydb:us-west-2:49165xxxxxx:parametergroup/my-parameter-group"
    }
}
```
For more information, see [Modifying a parameter group](https://docs.aws.amazon.com/memorydb/latest/devguide/parametergroups.modifying.html) in the *MemoryDB User Guide*.
+  For API details, see [UpdateParameterGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/memorydb/update-parameter-group.html) in *AWS CLI Command Reference*.

## update-subnet-group

<a name="memorydb_UpdateSubnetGroup_cli_topic"></a>

The following code example shows how to use update-subnet-group.

AWS CLI
To update a subnet group
The following update-subnet-group example updates a subnet group's subnet ID.

```
aws memorydb update-subnet-group \
    --subnet-group-name {{my-sg}} \
    --subnet-ids {{subnet-01f29d458f3xxxxx}}
```
Output:

```
{
    "SubnetGroup": {
        "Name": "my-sg-1",
        "Description": "my-sg",
        "VpcId": "vpc-09d2cfc01xxxxxxx",
        "Subnets": [
            {
                "Identifier": "subnet-01f29d458fxxxxxx",
                "AvailabilityZone": {
                    "Name": "us-west-2a"
                }
            }
        ],
        "ARN": "arn:aws:memorydb:us-west-2:491658xxxxxx:subnetgroup/my-sg"
    }
}
```
For more information, see [Subnets and subnet groups](https://docs.aws.amazon.com/memorydb/latest/devguide/subnetgroups.html) in the *MemoryDB User Guide*.
+  For API details, see [UpdateSubnetGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/memorydb/update-subnet-group.html) in *AWS CLI Command Reference*.
