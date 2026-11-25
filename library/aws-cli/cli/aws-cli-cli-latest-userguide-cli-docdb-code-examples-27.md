---
title: "Amazon DocumentDB examples using AWS CLI: modify-db-subnet-group"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_docdb_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon DocumentDB examples using AWS CLI: modify-db-subnet-group."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples-26.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples-28.md
---

# Amazon DocumentDB examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_docdb_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon DocumentDB examples using AWS CLI: modify-db-subnet-group.

## modify-db-subnet-group

<a name="docdb_ModifyDbSubnetGroup_cli_topic"></a>

The following code example shows how to use modify-db-subnet-group.

AWS CLI
To modify an Amazon DocumentDB subnet group
The following modify-db-subnet-group example modifies the subnet group sample-subnet-group by adding the specified subnets and a new description.

```
aws docdb modify-db-subnet-group \
    --db-subnet-group-name {{sample-subnet-group}} \
    --subnet-ids {{subnet-b3806e8f}} {{subnet-53ab3636}} {{subnet-991cb8d0}} \
    --db-subnet-group-description {{"New subnet description"}}
```
Output:

```
{
    "DBSubnetGroup": {
        "DBSubnetGroupName": "sample-subnet-group",
        "SubnetGroupStatus": "Complete",
        "DBSubnetGroupArn": "arn:aws:rds:us-west-2:123456789012:subgrp:sample-subnet-group",
        "VpcId": "vpc-91280df6",
        "DBSubnetGroupDescription": "New subnet description",
        "Subnets": [
            {
                "SubnetIdentifier": "subnet-b3806e8f",
                "SubnetStatus": "Active",
                "SubnetAvailabilityZone": {
                    "Name": "us-west-2a"
                }
            },
            {
                "SubnetIdentifier": "subnet-53ab3636",
                "SubnetStatus": "Active",
                "SubnetAvailabilityZone": {
                    "Name": "us-west-2c"
                }
            },
            {
                "SubnetIdentifier": "subnet-991cb8d0",
                "SubnetStatus": "Active",
                "SubnetAvailabilityZone": {
                    "Name": "us-west-2b"
                }
            }
        ]
    }
}
```
For more information, see [Modifying an Amazon DocumentDB Subnet Group](https://docs.aws.amazon.com/documentdb/latest/devguide/document-db-subnet-group-modify.html) in the *Amazon DocumentDB Developer Guide*.
+  For API details, see [ModifyDbSubnetGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/docdb/modify-db-subnet-group.html) in *AWS CLI Command Reference*.

## modify-event-subscription

<a name="docdb_ModifyEventSubscription_cli_topic"></a>

The following code example shows how to use modify-event-subscription.

AWS CLI
To modify an event notification subscription
The following modify-event-subscription example adds the notification event category to the specified subscription and disables it. When you specify --event-categories, you must also specify --source-type.

```
aws docdb modify-event-subscription \
    --subscription-name {{docdb-cluster-events}} \
    --source-type {{db-cluster}} \
    --event-categories {{failure}} {{maintenance}} {{notification}} \
    --no-enabled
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
+  For API details, see [ModifyEventSubscription](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/docdb/modify-event-subscription.html) in *AWS CLI Command Reference*.
