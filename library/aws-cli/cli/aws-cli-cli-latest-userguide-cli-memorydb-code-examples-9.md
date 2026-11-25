---
title: "MemoryDB examples using AWS CLI: describe-parameters (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_memorydb_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use MemoryDB examples using AWS CLI: describe-parameters (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-memorydb-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-memorydb-code-examples-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-memorydb-code-examples-10.md
---

# MemoryDB examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_memorydb_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MemoryDB examples using AWS CLI: describe-parameters (cont. 2).

## describe-parameters (cont. 2)

For more information, see [Configuring engine parameters using parameter groups](https://docs.aws.amazon.com/memorydb/latest/devguide/parametergroups.html) in the *MemoryDB User Guide*.
+  For API details, see [DescribeParameters](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/memorydb/describe-parameters.html) in *AWS CLI Command Reference*.

## describe-snapshots

<a name="memorydb_DescribeSnapshots_cli_topic"></a>

The following code example shows how to use describe-snapshots.

AWS CLI
To return a list of snapshots
The following describe-snapshots example returns a list of snapshots.

```
aws memorydb describe-snapshots
```
Output:

```
{
    "Snapshots": [
        {
            "Name": "my-cluster-snapshot",
            "Status": "available",
            "Source": "manual",
            "ARN": "arn:aws:memorydb:us-west-2:491658xxxxxx2:snapshot/my-cluster-snapshot",
            "ClusterConfiguration": {
                "Name": "my-cluster",
                "Description": " ",
                "NodeType": "db.r6g.large",
                "EngineVersion": "6.2",
                "MaintenanceWindow": "wed:03:00-wed:04:00",
                "Port": 6379,
                "ParameterGroupName": "default.memorydb-redis6",
                "SubnetGroupName": "my-sg",
                "VpcId": "vpc-862574fc",
                "SnapshotRetentionLimit": 0,
                "SnapshotWindow": "04:30-05:30",
                "NumShards": 2
            }
        }
    ]
}
```
For more information, see [Snapshot and restore](https://docs.aws.amazon.com/memorydb/latest/devguide/snapshots.html) in the *MemoryDB User Guide*.
+  For API details, see [DescribeSnapshots](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/memorydb/describe-snapshots.html) in *AWS CLI Command Reference*.

## describe-subnet-groups

<a name="memorydb_DescribeSubnetGroups_cli_topic"></a>

The following code example shows how to use describe-subnet-groups.

AWS CLI
To return a list of subnet groups
The following describe-subnet-groups example returns a list of subnet groups.

```
aws memorydb describe-subnet-groups
```
Output:

```
{
    "SubnetGroups": [
        {
            "Name": "my-sg",
            "Description": "pat-sg",
            "VpcId": "vpc-86xxx4fc",
            "Subnets": [
                {
                    "Identifier": "subnet-faxx84a6",
                    "AvailabilityZone": {
                        "Name": "us-west-2b"
                    }
                },
                {
                    "Identifier": "subnet-56xxf61b",
                    "AvailabilityZone": {
                        "Name": "us-west-2a"
                    }
                }
            ],
            "ARN": "arn:aws:memorydb:us-west-2:49165xxxxxx:subnetgroup/my-sg"
        }
    ]
}
```
For more information, see [Subnets and subnet groups](https://docs.aws.amazon.com/memorydb/latest/devguide/subnetgroups.html) in the *MemoryDB User Guide*.
+  For API details, see [DescribeSubnetGroups](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/memorydb/describe-subnet-groups.html) in *AWS CLI Command Reference*.
