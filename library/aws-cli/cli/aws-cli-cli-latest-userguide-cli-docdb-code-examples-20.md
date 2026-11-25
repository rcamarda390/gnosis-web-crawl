---
title: "Amazon DocumentDB examples using AWS CLI: describe-events (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_docdb_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon DocumentDB examples using AWS CLI: describe-events (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples-19.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples-21.md
---

# Amazon DocumentDB examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_docdb_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon DocumentDB examples using AWS CLI: describe-events (cont. 2).

## describe-events (cont. 2)

For more information, see [Viewing Amazon DocumentDB events](https://docs.aws.amazon.com/documentdb/latest/devguide/managing-events.html#viewing-events) in the *Amazon DocumentDB Developer Guide*.
+  For API details, see [DescribeEvents](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/docdb/describe-events.html) in *AWS CLI Command Reference*.

## describe-global-clusters

<a name="docdb_DescribeGlobalClusters_cli_topic"></a>

The following code example shows how to use describe-global-clusters.

AWS CLI
To describe a global DB cluster
The following describe-global-clusters example displays the details of the specified Amazon DocumentDB global DB cluster, including its primary cluster and its secondary cluster in another AWS Region.

```
aws docdb describe-global-clusters \
    --global-cluster-identifier {{docdb-global-cluster}}
```
Output:

## describe-global-clusters (cont. 1)

```
{
    "GlobalClusters": [
        {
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
    ]
}
```
For more information, see [Managing an Amazon DocumentDB global cluster](https://docs.aws.amazon.com/documentdb/latest/devguide/global-clusters.manage.html) in the *Amazon DocumentDB Developer Guide*.
+  For API details, see [DescribeGlobalClusters](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/docdb/describe-global-clusters.html) in *AWS CLI Command Reference*.

## describe-orderable-db-instance-options

<a name="docdb_DescribeOrderableDbInstanceOptions_cli_topic"></a>

The following code example shows how to use describe-orderable-db-instance-options.

AWS CLI
To find the Amazon DocumentDB instance options you can order
The following describe-orderable-db-instance-options example lists all instance options for Amazon DocumentDB for a region.

```
aws {{docdb}} describe-orderable-db-instance-options \
    --engine docdb
```
Output:
