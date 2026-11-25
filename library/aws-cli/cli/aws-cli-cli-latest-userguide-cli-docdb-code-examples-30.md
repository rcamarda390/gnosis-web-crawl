---
title: "Amazon DocumentDB examples using AWS CLI: remove-from-global-cluster"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_docdb_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon DocumentDB examples using AWS CLI: remove-from-global-cluster."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples-29.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples-31.md
---

# Amazon DocumentDB examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_docdb_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon DocumentDB examples using AWS CLI: remove-from-global-cluster.

## remove-from-global-cluster

<a name="docdb_RemoveFromGlobalCluster_cli_topic"></a>

The following code example shows how to use remove-from-global-cluster.

AWS CLI
To remove a cluster from a global DB cluster
The following remove-from-global-cluster example detaches the specified cluster from an Amazon DocumentDB global DB cluster. The cluster becomes a standalone cluster. In this example, it was the last remaining member, so GlobalClusterMembers is empty.

```
aws docdb remove-from-global-cluster \
    --global-cluster-identifier {{docdb-global-cluster}} \
    --db-cluster-identifier {{arn:aws:rds:us-west-2:123456789012:cluster:docdb-secondary-cluster}}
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
        "GlobalClusterMembers": [],
        "TagList": []
    }
}
```
For more information, see [Removing a cluster from an Amazon DocumentDB global cluster](https://docs.aws.amazon.com/documentdb/latest/devguide/global-clusters.manage.html#global-clusters.remove) in the *Amazon DocumentDB Developer Guide*.
+  For API details, see [RemoveFromGlobalCluster](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/docdb/remove-from-global-cluster.html) in *AWS CLI Command Reference*.

## remove-source-identifier-from-subscription

<a name="docdb_RemoveSourceIdentifierFromSubscription_cli_topic"></a>

The following code example shows how to use remove-source-identifier-from-subscription.

AWS CLI
To remove a source from an event notification subscription
The following remove-source-identifier-from-subscription example removes the Amazon DocumentDB cluster docdb-primary-cluster from the specified subscription.

```
aws docdb remove-source-identifier-from-subscription \
    --subscription-name {{docdb-cluster-events}} \
    --source-identifier {{docdb-primary-cluster}}
```
Output:

```
{
    "EventSubscription": {
        "CustomerAwsId": "123456789012",
        "CustSubscriptionId": "docdb-cluster-events",
        "SnsTopicArn": "arn:aws:sns:us-west-2:123456789012:docdb-events",
        "Status": "active",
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
For more information, see [Managing Amazon DocumentDB event notification subscriptions](https://docs.aws.amazon.com/documentdb/latest/devguide/event-subscriptions.managing.html) in the *Amazon DocumentDB Developer Guide*.
+  For API details, see [RemoveSourceIdentifierFromSubscription](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/docdb/remove-source-identifier-from-subscription.html) in *AWS CLI Command Reference*.

## remove-tags-from-resource

<a name="docdb_RemoveTagsFromResource_cli_topic"></a>

The following code example shows how to use remove-tags-from-resource.

AWS CLI
To remove tags from an Amazon DocumentDB resource
The following remove-tags-from-resource example removes the tag with the key named B from the Amazon DocumentDB cluster sample-cluster.

```
aws docdb remove-tags-from-resource \
    --resource-name {{arn:aws:rds:us-west-2:123456789012:cluster:sample-cluster}} \
    --tag-keys {{B}}
```
This command produces no output.
For more information, see [Removing Tags from an Amazon DocumentDBResource](https://docs.aws.amazon.com/documentdb/latest/developerguide/tagging.html#tagging-remove) in the *Amazon DocumentDB Developer Guide*.
+  For API details, see [RemoveTagsFromResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/docdb/remove-tags-from-resource.html) in *AWS CLI Command Reference*.
