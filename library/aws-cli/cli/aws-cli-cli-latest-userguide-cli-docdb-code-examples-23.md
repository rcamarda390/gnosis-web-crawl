---
title: "Amazon DocumentDB examples using AWS CLI: failover-global-cluster"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_docdb_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon DocumentDB examples using AWS CLI: failover-global-cluster."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples-22.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples-24.md
---

# Amazon DocumentDB examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_docdb_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon DocumentDB examples using AWS CLI: failover-global-cluster.

## failover-global-cluster

<a name="docdb_FailoverGlobalCluster_cli_topic"></a>

The following code example shows how to use failover-global-cluster.

AWS CLI
To fail over a global DB cluster
The following failover-global-cluster example promotes the specified cluster to be the primary cluster of the global DB cluster.

```
aws docdb failover-global-cluster \
    --region {{us-east-1}} \
    --global-cluster-identifier {{docdb-global-cluster}} \
    --target-db-cluster-identifier {{arn:aws:rds:us-west-2:123456789012:cluster:docdb-primary-cluster}} \
    --allow-data-loss
```
Output:

## failover-global-cluster (cont. 1)

```
{
    "GlobalCluster": {
        "GlobalClusterIdentifier": "docdb-global-cluster",
        "GlobalClusterResourceId": "cluster-a1b2c3d4e5f6a7b8",
        "GlobalClusterArn": "arn:aws:rds::123456789012:global-cluster:docdb-global-cluster",
        "Status": "failing-over",
        "Engine": "docdb",
        "EngineVersion": "8.0.0",
        "StorageEncrypted": true,
        "DeletionProtection": true,
        "GlobalClusterMembers": [
            {
                "DBClusterArn": "arn:aws:rds:us-west-2:123456789012:cluster:docdb-primary-cluster",
                "Readers": [],
                "IsWriter": false,
                "SynchronizationStatus": "connected"
            },
            {
                "DBClusterArn": "arn:aws:rds:us-east-1:123456789012:cluster:docdb-secondary-cluster",
                "Readers": [
                    "arn:aws:rds:us-west-2:123456789012:cluster:docdb-primary-cluster"
                ],
                "IsWriter": true,
                "SynchronizationStatus": "connected"
            }
        ],
        "FailoverState": {
            "Status": "pending",
            "FromDbClusterArn": "arn:aws:rds:us-east-1:123456789012:cluster:docdb-secondary-cluster",
            "ToDbClusterArn": "arn:aws:rds:us-west-2:123456789012:cluster:docdb-primary-cluster",
            "IsDataLossAllowed": true
        },
        "TagList": []
    }
}
```
For more information, see [Performing a manual failover for an Amazon DocumentDB global cluster](https://docs.aws.amazon.com/documentdb/latest/devguide/global-clusters-disaster-recovery.html#manual-failover) in the *Amazon DocumentDB Developer Guide*.
+  For API details, see [FailoverGlobalCluster](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/docdb/failover-global-cluster.html) in *AWS CLI Command Reference*.

## list-tags-for-resource

<a name="docdb_ListTagsForResource_cli_topic"></a>

The following code example shows how to use list-tags-for-resource.

AWS CLI
To list all the tags on an Amazon DocumentDB resource
The following list-tags-for-resource example lists all tags on the Amazon DocumentDB cluster sample-cluster.

```
aws docdb list-tags-for-resource \
    --resource-name {{arn:aws:rds:us-west-2:123456789012:cluster:sample-cluster}}
```
Output:

```
{
    "TagList": [
        {
            "Key": "A",
            "Value": "ALPHA"
        },
        {
            "Key": "B",
            "Value": ""
        },
        {
            "Key": "C",
            "Value": "CHARLIE"
        }
    ]
}
```
For more information, see [Listing Tags on an Amazon DocumentDB Resource](https://docs.aws.amazon.com/documentdb/latest/developerguide/tagging.html#tagging-list) in the *Amazon DocumentDB Developer Guide*.
+  For API details, see [ListTagsForResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/docdb/list-tags-for-resource.html) in *AWS CLI Command Reference*.
