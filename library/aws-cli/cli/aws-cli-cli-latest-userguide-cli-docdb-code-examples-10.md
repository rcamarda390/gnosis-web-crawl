---
title: "Amazon DocumentDB examples using AWS CLI: delete-db-subnet-group"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_docdb_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon DocumentDB examples using AWS CLI: delete-db-subnet-group."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples-9.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples-11.md
---

# Amazon DocumentDB examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_docdb_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon DocumentDB examples using AWS CLI: delete-db-subnet-group.

## delete-db-subnet-group

<a name="docdb_DeleteDbSubnetGroup_cli_topic"></a>

The following code example shows how to use delete-db-subnet-group.

AWS CLI
To delete an Amazon DocumentDB subnet group
The following delete-db-subnet-group example deletes the Amazon DocumentDB subnet group sample-subnet-group.

```
aws docdb delete-db-subnet-group \
    --db-subnet-group-name {{sample-subnet-group}}
```
This command produces no output.
For more information, see [Deleting an Amazon DocumentDB Subnet Group](https://docs.aws.amazon.com/documentdb/latest/devguide/document-db-subnet-group-delete.html) in the *Amazon DocumentDB Developer Guide*.
+  For API details, see [DeleteDbSubnetGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/docdb/delete-db-subnet-group.html) in *AWS CLI Command Reference*.

## delete-event-subscription

<a name="docdb_DeleteEventSubscription_cli_topic"></a>

The following code example shows how to use delete-event-subscription.

AWS CLI
To delete an event notification subscription
The following delete-event-subscription example deletes the specified event notification subscription.

```
aws docdb delete-event-subscription \
    --subscription-name {{docdb-cluster-events}}
```
Output:

```
{
    "EventSubscription": {
        "CustomerAwsId": "123456789012",
        "CustSubscriptionId": "docdb-cluster-events",
        "SnsTopicArn": "arn:aws:sns:us-west-2:123456789012:docdb-events",
        "Status": "deleting",
        "SubscriptionCreationTime": "2026-10-29 13:06:47.837",
        "SourceType": "db-cluster",
        "EventCategoriesList": [
            "failure",
            "maintenance",
            "notification"
        ],
        "Enabled": false,
        "EventSubscriptionArn": "arn:aws:rds:us-west-2:123456789012:es:docdb-cluster-events"
    }
}
```
For more information, see [Deleting an Amazon DocumentDB event notification subscription](https://docs.aws.amazon.com/documentdb/latest/devguide/event-subscriptions.managing.html#event-subscriptions.delete) in the *Amazon DocumentDB Developer Guide*.
+  For API details, see [DeleteEventSubscription](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/docdb/delete-event-subscription.html) in *AWS CLI Command Reference*.

## delete-global-cluster

<a name="docdb_DeleteGlobalCluster_cli_topic"></a>

The following code example shows how to use delete-global-cluster.

AWS CLI
To delete a global DB cluster
The following delete-global-cluster example deletes an Amazon DocumentDB global DB cluster. Before you delete a global DB cluster, you must remove all of its member clusters and turn off deletion protection. The output shows the cluster that you're deleting, but subsequent describe-global-clusters commands don't list that DB cluster.

```
aws docdb delete-global-cluster \
    --global-cluster-identifier {{docdb-global-cluster}}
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
        "GlobalClusterMembers": [],
        "TagList": []
    }
}
```
For more information, see [Deleting a cluster from an Amazon DocumentDB global cluster](https://docs.aws.amazon.com/documentdb/latest/devguide/global-clusters.manage.html#global-clusters.delete) in the *Amazon DocumentDB Developer Guide*.
+  For API details, see [DeleteGlobalCluster](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/docdb/delete-global-cluster.html) in *AWS CLI Command Reference*.
