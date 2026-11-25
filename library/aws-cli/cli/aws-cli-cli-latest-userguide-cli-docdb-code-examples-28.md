---
title: "Amazon DocumentDB examples using AWS CLI: modify-global-cluster"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_docdb_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon DocumentDB examples using AWS CLI: modify-global-cluster."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples-27.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples-29.md
---

# Amazon DocumentDB examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_docdb_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon DocumentDB examples using AWS CLI: modify-global-cluster.

## modify-global-cluster

<a name="docdb_ModifyGlobalCluster_cli_topic"></a>

The following code example shows how to use modify-global-cluster.

AWS CLI
To modify a global DB cluster
The following modify-global-cluster example enables deletion protection for an Amazon DocumentDB global DB cluster.

```
aws docdb modify-global-cluster \
    --global-cluster-identifier {{docdb-global-cluster}} \
    --deletion-protection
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
        "DeletionProtection": true,
        "GlobalClusterMembers": [
            {
                "DBClusterArn": "arn:aws:rds:us-west-2:123456789012:cluster:docdb-primary-cluster",
                "Readers": [
                    "arn:aws:rds:us-east-1:123456789012:cluster:docdb-secondary-cluster"
                ],
                "IsWriter": true,
                "SynchronizationStatus": "connected"
            },
            {
                "DBClusterArn": "arn:aws:rds:us-east-1:123456789012:cluster:docdb-secondary-cluster",
                "Readers": [],
                "IsWriter": false,
                "SynchronizationStatus": "connected"
            }
        ],
        "TagList": []
    }
}
```
For more information, see [Modifying an Amazon DocumentDB global cluster](https://docs.aws.amazon.com/documentdb/latest/devguide/global-clusters.manage.html#global-clusters.modify) in the *Amazon DocumentDB Developer Guide*.
+  For API details, see [ModifyGlobalCluster](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/docdb/modify-global-cluster.html) in *AWS CLI Command Reference*.

## reboot-db-instance

<a name="docdb_RebootDbInstance_cli_topic"></a>

The following code example shows how to use reboot-db-instance.

AWS CLI
To reboot an Amazon DocumentDB instance
The following reboot-db-instance example reboots the Amazon DocumentDB instance sample-cluster2.

```
aws docdb reboot-db-instance \
    --db-instance-identifier {{sample-cluster2}}
```
This command produces no output. Output:
