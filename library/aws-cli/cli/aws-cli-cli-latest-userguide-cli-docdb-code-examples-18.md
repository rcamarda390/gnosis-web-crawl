---
title: "Amazon DocumentDB examples using AWS CLI: describe-event-subscriptions"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_docdb_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon DocumentDB examples using AWS CLI: describe-event-subscriptions."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples-17.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples-19.md
---

# Amazon DocumentDB examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_docdb_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon DocumentDB examples using AWS CLI: describe-event-subscriptions.

## describe-event-subscriptions

<a name="docdb_DescribeEventSubscriptions_cli_topic"></a>

The following code example shows how to use describe-event-subscriptions.

AWS CLI
To describe an event notification subscription
The following describe-event-subscriptions example displays the details of the specified event notification subscription.

```
aws docdb describe-event-subscriptions \
    --subscription-name {{docdb-cluster-events}}
```
Output:

```
{
    "EventSubscriptionsList": [
        {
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
    ]
}
```
For more information, see [Managing Amazon DocumentDB event notification subscriptions](https://docs.aws.amazon.com/documentdb/latest/devguide/event-subscriptions.managing.html) in the *Amazon DocumentDB Developer Guide*.
+  For API details, see [DescribeEventSubscriptions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/docdb/describe-event-subscriptions.html) in *AWS CLI Command Reference*.

## describe-events

<a name="docdb_DescribeEvents_cli_topic"></a>

The following code example shows how to use describe-events.

AWS CLI
To list Amazon DocumentDB events
The following describe-events example lists all the Amazon DocumentDB events for the last 24 hours (1440 minutes).

```
aws docdb describe-events \
    --duration {{1440}}
```
This command produces no output. Output:
