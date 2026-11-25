---
title: "Amazon DocumentDB examples using AWS CLI: create-global-cluster"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_docdb_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon DocumentDB examples using AWS CLI: create-global-cluster."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples-8.md
---

# Amazon DocumentDB examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_docdb_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon DocumentDB examples using AWS CLI: create-global-cluster.

## create-global-cluster

<a name="docdb_CreateGlobalCluster_cli_topic"></a>

The following code example shows how to use create-global-cluster.

AWS CLI
To create a global DB cluster
The following create-global-cluster example creates an Amazon DocumentDB global DB cluster that uses the specified cluster as its primary cluster.

```
aws docdb create-global-cluster \
    --global-cluster-identifier {{docdb-global-cluster}} \
    --source-db-cluster-identifier {{arn:aws:rds:us-west-2:123456789012:cluster:docdb-primary-cluster}}
```
Output:

```
{
    "GlobalCluster": {
        "GlobalClusterIdentifier": "docdb-global-cluster",
        "GlobalClusterResourceId": "cluster-a1b2c3d4e5f6a7b8",
        "GlobalClusterArn": "arn:aws:rds::123456789012:global-cluster:docdb-global-cluster",
        "Status": "available",
        "Engine": "docdb",
        "EngineVersion": "8.0.0",
        "StorageEncrypted": true,
        "DeletionProtection": false,
        "GlobalClusterMembers": [
            {
                "DBClusterArn": "arn:aws:rds:us-west-2:123456789012:cluster:docdb-primary-cluster",
                "Readers": [],
                "IsWriter": true,
                "SynchronizationStatus": "connected"
            }
        ],
        "TagList": []
    }
}
```
For more information, see [Creating an Amazon DocumentDB global cluster](https://docs.aws.amazon.com/documentdb/latest/devguide/global-clusters.get-started.html#global-clusters-create) in the *Amazon DocumentDB Developer Guide*.
+  For API details, see [CreateGlobalCluster](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/docdb/create-global-cluster.html) in *AWS CLI Command Reference*.

## delete-db-cluster-parameter-group

<a name="docdb_DeleteDbClusterParameterGroup_cli_topic"></a>

The following code example shows how to use delete-db-cluster-parameter-group.

AWS CLI
To delete an Amazon DocumentDB cluster parameter group
The following delete-db-cluster-parameter-group example deletes the Amazon DocumentDB parameter group sample-parameter-group.

```
aws docdb delete-db-cluster-parameter-group \
    --db-cluster-parameter-group-name {{sample-parameter-group}}
```
This command produces no output.
For more information, see [Deleting an Amazon DocumentDB Cluster Parameter Group](https://docs.aws.amazon.com/documentdb/latest/developerguide/db-cluster-parameter-group-delete.html) in the *Amazon DocumentDB Developer Guide*.
+  For API details, see [DeleteDbClusterParameterGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/docdb/delete-db-cluster-parameter-group.html) in *AWS CLI Command Reference*.
