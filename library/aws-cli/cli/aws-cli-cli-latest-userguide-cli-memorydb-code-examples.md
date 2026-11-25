---
title: "MemoryDB examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_memorydb_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use MemoryDB examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-memorydb-code-examples-2.md
---

# MemoryDB examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_memorydb_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MemoryDB examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with MemoryDB.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## copy-snapshot

<a name="memorydb_CopySnapshot_cli_topic"></a>

The following code example shows how to use copy-snapshot.

AWS CLI
To copy a snapshot
The following copy-snapshot example creates a copy of a snapshot.

```
aws memorydb copy-snapshot \
    --source-snapshot-name {{my-cluster-snapshot}} \
    --target-snapshot-name {{my-cluster-snapshot-copy}}
```
Output:

```
{
    "Snapshot": {
        "Name": "my-cluster-snapshot-copy",
        "Status": "creating",
        "Source": "manual",
        "ARN": "arn:aws:memorydb:us-west-2:491658xxxxxx:snapshot/my-cluster-snapshot-copy",
        "ClusterConfiguration": {
            "Name": "my-cluster",
            "Description": " ",
            "NodeType": "db.r6g.large",
            "EngineVersion": "6.2",
            "MaintenanceWindow": "wed:03:00-wed:04:00",
            "Port": 6379,
            "ParameterGroupName": "default.memorydb-redis6",
            "SubnetGroupName": "my-sg",
            "VpcId": "vpc-xx2574fc",
            "SnapshotRetentionLimit": 0,
            "SnapshotWindow": "04:30-05:30",
            "NumShards": 2
        }
    }
}
```
For more information, see [Copying a snapshot](https://docs.aws.amazon.com/memorydb/latest/devguide/snapshots-copying.html) in the *MemoryDB User Guide*.
+  For API details, see [CopySnapshot](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/memorydb/copy-snapshot.html) in *AWS CLI Command Reference*.

## create-acl

<a name="memorydb_CreateAcl_cli_topic"></a>

The following code example shows how to use create-acl.

AWS CLI
To create an ACL
The following create-acl example creates a new Access control list.

```
aws memorydb create-acl \
    --acl-name {{"new-acl-1"}} \
    --user-names {{"my-user"}}
```
Output:

```
{
    "ACL": {
        "Name": "new-acl-1",
        "Status": "creating",
        "UserNames": [
            "my-user"
        ],
        "MinimumEngineVersion": "6.2",
        "Clusters": [],
        "ARN": "arn:aws:memorydb:us-west-2:491658xxxxxx:acl/new-acl-1"
    }
}
```
For more information, see [Authenticating users with Access Control Lists](https://docs.aws.amazon.com/memorydb/latest/devguide/clusters.acls.html) in the *MemoryDB User Guide*.
+  For API details, see [CreateAcl](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/memorydb/create-acl.html) in *AWS CLI Command Reference*.
