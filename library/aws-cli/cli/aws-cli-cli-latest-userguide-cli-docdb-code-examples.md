---
title: "Amazon DocumentDB examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_docdb_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon DocumentDB examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples-2.md
---

# Amazon DocumentDB examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_docdb_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon DocumentDB examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Amazon DocumentDB.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## add-source-identifier-to-subscription

<a name="docdb_AddSourceIdentifierToSubscription_cli_topic"></a>

The following code example shows how to use add-source-identifier-to-subscription.

AWS CLI
To add a source to an event notification subscription
The following add-source-identifier-to-subscription example limits the specified subscription to events from the Amazon DocumentDB cluster docdb-primary-cluster.

```
aws docdb add-source-identifier-to-subscription \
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
        "SourceIdsList": [
            "docdb-primary-cluster"
        ],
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
+  For API details, see [AddSourceIdentifierToSubscription](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/docdb/add-source-identifier-to-subscription.html) in *AWS CLI Command Reference*.

## add-tags-to-resource

<a name="docdb_AddTagsToResource_cli_topic"></a>

The following code example shows how to use add-tags-to-resource.

AWS CLI
To add one or more tags to a specified resource
The following add-tags-to-resource example adds three tags to sample-cluster. One tag (CropB) has a key name but no value.

```
aws docdb add-tags-to-resource \
    --resource-name {{arn:aws:rds:us-west-2:123456789012:cluster:sample-cluster}} \
    --tags Key="CropA",Value="Apple" Key="CropB" Key="CropC",Value="Corn"
```
This command produces no output.
For more information, see [Tagging Amazon DocumentDB Resources](https://docs.aws.amazon.com/documentdb/latest/developerguide/tagging.html) in the *Amazon DocumentDB Developer Guide*.
+  For API details, see [AddTagsToResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/docdb/add-tags-to-resource.html) in *AWS CLI Command Reference*.
