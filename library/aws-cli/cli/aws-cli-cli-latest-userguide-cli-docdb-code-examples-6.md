---
title: "Amazon DocumentDB examples using AWS CLI: create-db-subnet-group"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_docdb_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon DocumentDB examples using AWS CLI: create-db-subnet-group."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples-7.md
---

# Amazon DocumentDB examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_docdb_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon DocumentDB examples using AWS CLI: create-db-subnet-group.

## create-db-subnet-group

<a name="docdb_CreateDbSubnetGroup_cli_topic"></a>

The following code example shows how to use create-db-subnet-group.

AWS CLI
To create an Amazon DocumentDB subnet group
The following create-db-subnet-group example creates an Amazon DocumentDB subnet group named sample-subnet-group.

```
aws docdb create-db-subnet-group \
    --db-subnet-group-description {{"a sample subnet group"}} \
    --db-subnet-group-name {{sample-subnet-group}} \
    --subnet-ids {{"subnet-29ab1025"}} {{"subnet-991cb8d0"}} {{"subnet-53ab3636"}}
```
Output:

```
{
    "DBSubnetGroup": {
        "SubnetGroupStatus": "Complete",
        "DBSubnetGroupName": "sample-subnet-group",
        "DBSubnetGroupDescription": "a sample subnet group",
        "VpcId": "vpc-91280df6",
        "DBSubnetGroupArn": "arn:aws:rds:us-west-2:123456789012:subgrp:sample-subnet-group",
        "Subnets": [
            {
                "SubnetStatus": "Active",
                "SubnetIdentifier": "subnet-53ab3636",
                "SubnetAvailabilityZone": {
                    "Name": "us-west-2d"
                }
            },
            {
                "SubnetStatus": "Active",
                "SubnetIdentifier": "subnet-991cb8d0",
                "SubnetAvailabilityZone": {
                    "Name": "us-west-2b"
                }
            },
            {
                "SubnetStatus": "Active",
                "SubnetIdentifier": "subnet-29ab1025",
                "SubnetAvailabilityZone": {
                    "Name": "us-west-2c"
                }
            }
        ]
    }
}
```
For more information, see [Creating an Amazon DocumentDB Subnet Group](https://docs.aws.amazon.com/documentdb/latest/devguide/document-db-subnet-group-create.html) in the *Amazon DocumentDB Developer Guide*.
+  For API details, see [CreateDbSubnetGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/docdb/create-db-subnet-group.html) in *AWS CLI Command Reference*.

## create-event-subscription

<a name="docdb_CreateEventSubscription_cli_topic"></a>

The following code example shows how to use create-event-subscription.

AWS CLI
To create an event notification subscription
The following create-event-subscription example creates a subscription that sends failure and maintenance events for Amazon DocumentDB clusters to the specified Amazon SNS topic.

```
aws docdb create-event-subscription \
    --subscription-name {{docdb-cluster-events}} \
    --sns-topic-arn {{arn:aws:sns:us-west-2:123456789012:docdb-events}} \
    --source-type {{db-cluster}} \
    --event-categories {{failure}} {{maintenance}}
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
            "maintenance"
        ],
        "Enabled": true,
        "EventSubscriptionArn": "arn:aws:rds:us-west-2:123456789012:es:docdb-cluster-events"
    }
}
```
For more information, see [Subscribing to Amazon DocumentDB events](https://docs.aws.amazon.com/documentdb/latest/devguide/event-subscriptions.subscribe.html) in the *Amazon DocumentDB Developer Guide*.
+  For API details, see [CreateEventSubscription](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/docdb/create-event-subscription.html) in *AWS CLI Command Reference*.
